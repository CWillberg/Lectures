// Überlaufprüfung: rendert Marp-HTML in headless Chrome und meldet Elemente,
// die über den Folienrand (1280x720) hinausragen.
//
// Aufruf: node overflow.mjs <deck.html> [<deck2.html> ...]
// Ausgabe: JSON {"<datei>": [{"slide": n, "dx": px, "dy": px, "what": "..."}]}
//
// puppeteer-core kommt aus der globalen marp-cli-Installation (Pfad per
// MARP_NODE_MODULES, sonst `npm root -g`/@marp-team/marp-cli/node_modules).
import { createRequire } from "node:module";
import { execSync } from "node:child_process";
import path from "node:path";
import { pathToFileURL } from "node:url";

const nm =
  process.env.MARP_NODE_MODULES ||
  path.join(execSync("npm root -g").toString().trim(), "@marp-team/marp-cli/node_modules");
const require = createRequire(path.join(nm, "noop.js"));
const puppeteer = require("puppeteer-core");

const CHROME = process.env.CHROME_PATH || "/usr/bin/google-chrome";
const TOL = 4; // px Toleranz

const browser = await puppeteer.launch({
  executablePath: CHROME,
  headless: true,
  args: ["--no-sandbox", "--allow-file-access-from-files"],
});
const result = {};
try {
  for (const file of process.argv.slice(2)) {
    const page = await browser.newPage();
    await page.setViewport({ width: 1280, height: 720 });
    // Eingebettete Videos/Iframes nicht laden – nur ihre Box zählt für das Layout
    await page.setRequestInterception(true);
    page.on("request", (req) => {
      const t = req.resourceType();
      if ((t === "document" && req.frame() !== page.mainFrame()) || t === "media") req.abort();
      else req.continue();
    });
    try {
      await page.goto(pathToFileURL(path.resolve(file)).href, { waitUntil: "domcontentloaded", timeout: 90000 });
    } catch (e) {
      result[file] = [{ slide: 0, dx: 0, dy: 0, what: `Laden fehlgeschlagen: ${e.message.slice(0, 80)}` }];
      await page.close();
      continue;
    }
    // Auf Bilder warten, aber höchstens 45 s – ein hängender externer Server
    // soll nicht den ganzen Foliensatz blockieren. Nicht geladene Bilder -> stderr.
    const t0 = Date.now();
    let pending = [];
    while (Date.now() - t0 < 45000) {
      pending = await page.evaluate(() =>
        [...document.images].filter((i) => !i.complete).map((i) => i.src));
      if (!pending.length) break;
      await new Promise((r) => setTimeout(r, 500));
    }
    for (const u of pending) console.error(`  Hinweis ${file}: Bild nicht geladen (Zeitlimit): ${u.slice(0, 100)}`);
    await page.evaluate(() => document.fonts && document.fonts.ready);
    result[file] = await page.evaluate((TOL) => {
      const out = [];
      // Eine Folie = ein <svg data-marpit-svg>. Bei Hintergrundbildern (![bg])
      // enthält es mehrere <section>; geprüft wird nur der Inhalts-Teil.
      document.querySelectorAll("svg[data-marpit-svg]").forEach((svg, i) => {
        const sec = [...svg.querySelectorAll(":scope > foreignObject > section")].find((s) => {
          const ab = s.getAttribute("data-marpit-advanced-background");
          return !ab || ab === "content";
        });
        if (!sec) return;
        const sr = sec.getBoundingClientRect();
        if (!sr.width) return;
        const s = sr.width / 1280;
        const hits = [];
        sec.querySelectorAll("*").forEach((el) => {
          const cs = getComputedStyle(el);
          if (cs.display === "none" || cs.visibility === "hidden" || cs.position === "fixed") return;
          if (el.closest("style,script,svg[data-marpit-svg] > defs")) return;
          // KaTeX: unsichtbare MathML-Kopie (1px, clip) nicht prüfen
          if (el.closest(".katex-mathml")) return;
          // zugeklappte <details>: nur <summary> ist sichtbar
          const det = el.closest("details:not([open])");
          if (det && !el.closest("summary") && el !== det) return;
          // sichtbarer Bereich = Box geschnitten mit allen Vorfahren, die abschneiden
          const b = el.getBoundingClientRect();
          const r = { left: b.left, right: b.right, top: b.top, bottom: b.bottom };
          for (let a = el.parentElement; a && a !== sec; a = a.parentElement) {
            const acs = getComputedStyle(a);
            if (acs.overflowX !== "visible" || acs.overflowY !== "visible" || acs.clip !== "auto") {
              const ar = a.getBoundingClientRect();
              if (acs.overflowX !== "visible" || acs.clip !== "auto") {
                r.left = Math.max(r.left, ar.left); r.right = Math.min(r.right, ar.right);
              }
              if (acs.overflowY !== "visible" || acs.clip !== "auto") {
                r.top = Math.max(r.top, ar.top); r.bottom = Math.min(r.bottom, ar.bottom);
              }
            }
          }
          r.width = r.right - r.left; r.height = r.bottom - r.top;
          if (r.width < 1 || r.height < 1) return;
          const dx = Math.max(0, (r.right - sr.right) / s, (sr.left - r.left) / s);
          const dy = Math.max(0, (r.bottom - sr.bottom) / s, (sr.top - r.top) / s);
          if (dx > TOL || dy > TOL) {
            // nur das innerste überstehende Element melden
            const childOver = [...el.children].some((c) => {
              const cr = c.getBoundingClientRect();
              return cr.width >= 1 && (cr.bottom - sr.bottom > TOL * s || cr.right - sr.right > TOL * s);
            });
            if (childOver) return;
            const txt = (el.alt || el.getAttribute("src") || el.textContent || "").trim().replace(/\s+/g, " ");
            hits.push({ slide: i + 1, dx: Math.round(dx), dy: Math.round(dy),
                        what: `<${el.tagName.toLowerCase()}> ${txt.slice(0, 60)}` });
          }
        });
        hits.sort((a, b) => b.dx + b.dy - (a.dx + a.dy));
        out.push(...hits.slice(0, 3));
      });
      return out;
    }, TOL);
    await page.close();
  }
} finally {
  await browser.close();
}
console.log(JSON.stringify(result));
