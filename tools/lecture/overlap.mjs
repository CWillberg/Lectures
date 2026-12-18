// Überlappungsprüfung: rendert Marp-HTML in headless Chrome und meldet Text,
// Bilder, Formeln und Kästen, die sich gegenseitig oder das h2-Logo überdecken.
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
    result[file] = await page.evaluate(() => {
      const LOGO = { left: 1158, right: 1280, top: 0, bottom: 108 };
      const out = [];
      document.querySelectorAll("svg[data-marpit-svg]").forEach((svg, i) => {
        const sec = [...svg.querySelectorAll(":scope > foreignObject > section")].find((s) => {
          const ab = s.getAttribute("data-marpit-advanced-background");
          return !ab || ab === "content";
        });
        if (!sec) return;
        // Maßstab und Ursprung vom <svg> (1280 × 720): bei geteiltem Hintergrund
        // (![bg right]) ist die Inhalts-<section> nur halb so breit
        const sr = svg.getBoundingClientRect();
        if (!sr.width) return;
        const s = sr.width / 1280;
        const rel = (b) => ({ left: (b.left - sr.left) / s, right: (b.right - sr.left) / s,
                              top: (b.top - sr.top) / s, bottom: (b.bottom - sr.top) / s });
        const vis = (el) => {
          for (let e = el; e && e !== sec; e = e.parentElement) {
            const cs = getComputedStyle(e);
            if (cs.display === "none" || cs.visibility === "hidden") return false;
            // Inhalt eines geschlossenen <details> ist unsichtbar (nur <summary> zählt)
            const pe = e.parentElement;
            if (pe && pe.tagName === "DETAILS" && !pe.open && e.tagName !== "SUMMARY") return false;
          }
          return true;
        };
        const atoms = [];
        const label = (el) => (el.alt || el.getAttribute("src") || el.textContent || "").trim().replace(/\s+/g, " ").slice(0, 40);
        // Bilder, Iframes, Formeln, farbige Kästen
        sec.querySelectorAll("img,iframe,video,canvas,.katex,svg:not([data-marpit-svg])").forEach((el) => {
          if (el.closest(".katex-mathml")) return;
          if (el.tagName === "svg" && el.closest(".katex")) return;
          if (el.parentElement && el.parentElement.closest(".katex")) return;
          if (!vis(el)) return;
          if (el.classList.contains("katex")) {
            // Formel: Glyphen-Rechtecke statt der (hohen) Inline-Box; eine
            // umbrechende Inline-Formel liegt so korrekt auf zwei Zeilen
            const html = el.querySelector(".katex-html") || el;
            const t = document.createTreeWalker(html, NodeFilter.SHOW_TEXT);
            for (let n = t.nextNode(); n; n = t.nextNode()) {
              if (!n.textContent.trim() || n.textContent === "\u200b") continue;
              const rg = document.createRange(); rg.selectNodeContents(n);
              for (const q of rg.getClientRects()) {
                if (q.width < 1 || q.height < 2) continue;
                atoms.push({ el, r: rel(q), kind: "formula", txt: label(el) });
              }
            }
            return;
          }
          const b = el.getBoundingClientRect();
          if (b.width < 2 || b.height < 2) return;
          atoms.push({ el, r: rel(b), kind: el.tagName.toLowerCase(), txt: label(el) });
        });
        sec.querySelectorAll("div,blockquote,table").forEach((el) => {
          const cs = getComputedStyle(el);
          const bg = cs.backgroundColor;
          const hasBg = bg && bg !== "rgba(0, 0, 0, 0)" && bg !== "transparent";
          if (!hasBg && cs.borderLeftWidth === "0px" && cs.borderTopWidth === "0px") return;
          if (!vis(el)) return;
          const b = el.getBoundingClientRect();
          if (b.width < 2 || b.height < 2) return;
          atoms.push({ el, r: rel(b), kind: "box", txt: label(el) });
        });
        // Text: Zeilenrechtecke der Textknoten
        const tw = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
        for (let n = tw.nextNode(); n; n = tw.nextNode()) {
          if (!n.textContent.trim()) continue;
          const p = n.parentElement;
          if (!p || p.closest(".katex,style,script")) continue;
          if (!vis(p)) continue;
          const rg = document.createRange(); rg.selectNodeContents(n);
          for (const b of rg.getClientRects()) {
            if (b.width < 2 || b.height < 2) continue;
            atoms.push({ el: p, r: rel(b), kind: "text", txt: n.textContent.trim().replace(/\s+/g, " ").slice(0, 40) });
          }
        }
        // Hintergrundbilder (![bg]) liegen in eigener <section> unter dem Inhalt
        svg.querySelectorAll(':scope > foreignObject > section[data-marpit-advanced-background="background"] figure').forEach((fg) => {
          const b = fg.getBoundingClientRect();
          if (b.width < 2 || b.height < 2) return;
          // sichtbare Bildfläche: bei "fit"/Prozent ist das Bild kleiner als die figure
          const st = getComputedStyle(fg);
          const m = /url\("?([^")]+)"?\)/.exec(st.backgroundImage);
          let r = rel(b);
          if (m && st.backgroundSize !== "cover") {
            const im = new Image(); im.src = m[1];
            if (im.naturalWidth) {
              const fw = r.right - r.left, fh = r.bottom - r.top;
              let w, h;
              const sz = st.backgroundSize;
              if (sz === "contain") { const k = Math.min(fw / im.naturalWidth, fh / im.naturalHeight); w = im.naturalWidth * k; h = im.naturalHeight * k; }
              else if (/%/.test(sz)) { const k = parseFloat(sz) / 100; const c = Math.min(fw / im.naturalWidth, fh / im.naturalHeight); w = im.naturalWidth * c * k * (fw / (im.naturalWidth * c)) ; w = fw * k; h = w * im.naturalHeight / im.naturalWidth; }
              else { w = fw; h = fh; }
              const cx = (r.left + r.right) / 2, cy = (r.top + r.bottom) / 2;
              r = { left: cx - w / 2, right: cx + w / 2, top: cy - h / 2, bottom: cy + h / 2 };
            }
          }
          atoms.push({ el: null, r, kind: "bg", txt: (m ? m[1].split("/").pop() : "bg").slice(0, 40) });
        });
        const isLogoSlide = getComputedStyle(sec).backgroundImage.includes("background.png");
        if (isLogoSlide) atoms.push({ el: null, r: LOGO, kind: "logo", txt: "h2-Logo" });
        const rel2 = (a, b) => a.el && b.el && (a.el === b.el || a.el.contains(b.el) || b.el.contains(a.el));
        const seen = new Set();
        for (let x = 0; x < atoms.length; x++) for (let y = x + 1; y < atoms.length; y++) {
          const a = atoms[x], b = atoms[y];
          if (a.el && a.el === b.el) continue;
          if (rel2(a, b)) continue;
          if (a.kind === "bg" && b.kind === "bg") continue;
          const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
          const h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
          if (w < 4 || h < 4 || w * h < 40) continue;
          // Text auf farbigem Kasten, in dem er nicht steht, ist Überlappung; Kasten in Kasten auch
          const key = `${i}|${a.kind}:${a.txt}|${b.kind}:${b.txt}`;
          if (seen.has(key)) continue; seen.add(key);
          out.push({ slide: i + 1, a: `${a.kind}: ${a.txt}`, b: `${b.kind}: ${b.txt}`, w: Math.round(w), h: Math.round(h) });
        }
      });
      return out;
    });
    await page.close();
  }
} finally {
  await browser.close();
}
console.log(JSON.stringify(result));
