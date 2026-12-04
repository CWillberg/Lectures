// Folieneinteilung exakt wie Marp: gibt pro Datei die Zeilenbereiche der Folien aus.
// Aufruf: node slides.mjs <index.md> [...]
// Ausgabe: JSON {"<datei>": [[startZeile, endZeile], ...]}  (0-basiert, Ende exklusiv)
import { createRequire } from "node:module";
import { execSync } from "node:child_process";
import { readFileSync } from "node:fs";
import path from "node:path";

const nm =
  process.env.MARP_NODE_MODULES ||
  path.join(execSync("npm root -g").toString().trim(), "@marp-team/marp-cli/node_modules");
const require = createRequire(path.join(nm, "noop.js"));
const { Marp } = require("@marp-team/marp-core");

const out = {};
for (const file of process.argv.slice(2)) {
  const marp = new Marp({ html: true });
  const tokens = marp.markdown.parse(readFileSync(file, "utf-8"), {});
  out[file] = tokens.filter((t) => t.type === "marpit_slide_open").map((t) => t.map);
}
console.log(JSON.stringify(out));
