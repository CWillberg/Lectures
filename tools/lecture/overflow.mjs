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
          // Tabellen/Code mit overflow:auto werden abgeschnitten statt überzustehen
          if (/^(TABLE|PRE)$/.test(el.tagName) && (cs.overflowX !== "visible" || cs.overflowY !== "visible")) {
            const cx = el.scrollWidth - el.clientWidth, cy = el.scrollHeight - el.clientHeight;
            if (cx > TOL || cy > TOL) {
              const txt = (el.textContent || "").trim().replace(/\s+/g, " ");
              hits.push({ slide: i + 1, dx: Math.max(0, cx), dy: Math.max(0, cy),
                          what: `<${el.tagName.toLowerCase()}> abgeschnitten: ${txt.slice(0, 50)}` });
            }
          }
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
        // Absolut positionierte Überschrift (h1 im Theme h2) darf keinen Inhalt überdecken.
        // Verglichen werden die Zeilen-Boxen von Text und Bildern, nicht die Element-Rahmen.
        const inkRects = (root) => {
          const rs = [];
          const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
          const rg = document.createRange();
          for (let n = w.nextNode(); n; n = w.nextNode()) {
            if (!n.textContent.trim() || n.parentElement.closest(".katex-mathml,style,script")) continue;
            rg.selectNodeContents(n);
            // Zeilenbox ohne Durchschuss (oben/unten je 20 %) ≈ sichtbare Glyphen
            for (const r of rg.getClientRects()) if (r.width > 1 && r.height > 1)
              rs.push({ left: r.left, right: r.right, top: r.top + 0.2 * r.height, bottom: r.bottom - 0.2 * r.height });
          }
          root.querySelectorAll("img,svg,.katex-display").forEach((e) => {
            const r = e.getBoundingClientRect(); if (r.width > 1 && r.height > 1) rs.push(r);
          });
          return rs;
        };
        sec.querySelectorAll(":scope > h1").forEach((h) => {
          if (getComputedStyle(h).position !== "absolute") return;
          const hrs = inkRects(h);
          for (const c of sec.children) {
            if (c === h || /^(HEADER|FOOTER|H1|STYLE|SCRIPT)$/.test(c.tagName)) continue;
            const ccs = getComputedStyle(c);
            if (ccs.position === "absolute" || ccs.display === "none") continue;
            let ov = 0;
            for (const cr of inkRects(c)) for (const hr of hrs) {
              const oy = (Math.min(hr.bottom, cr.bottom) - Math.max(hr.top, cr.top)) / s;
              const ox = (Math.min(hr.right, cr.right) - Math.max(hr.left, cr.left)) / s;
              if (ox > TOL && oy > TOL) ov = Math.max(ov, oy);
            }
            if (ov > TOL) {
              const txt = (c.textContent || "").trim().replace(/\s+/g, " ");
              hits.push({ slide: i + 1, dx: 0, dy: Math.round(ov),
                          what: `Überschrift (#) überdeckt <${c.tagName.toLowerCase()}> ${txt.slice(0, 40)}` });
              break;
            }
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
