# Peridynamics – Plan und Seminarkonzept

Interne Übersicht, kein Foliensatz. Regeln: `.claude/skills/vorlesung/SKILL.md`. Folien: Englisch.
Stand: 2026-12-16 – **Konzept, noch nicht umgesetzt.**

## Bestand

| Ordner | Inhalt | Art | Bemerkung |
|---|---|---|---|
| `pd_01` | Non-local mechanics, PD-Idee, Software, Seminar-/Projekt-Hinweise | Vorlesung | enthält Seminar- und Projektfolien |
| `pd_02` | Fundamentals: BB, OSB, NOSB, Correspondence, Horizont | Vorlesung | enthält 4 Übungen mit Lösung → gehören ins Seminar |
| `pd_03` | Seminar: Stab, PD-Steifigkeitsmatrix, Schädigung, erstes PeriLab-Modell | Seminar | YAML nutzt „Bond-based Elastic“ – mit installierter PeriLab-Version prüfen |

Installiert: Julia (juliaup), **PeriLab 1.0.6** (`~/.julia/packages/PeriLab`) – Beispiele u. a. Dogbone, DCB, ENF,
Compact_Tension, FEM_Bar/FEM_plate, Additive, 3d_printing_paper; Modelle: PD Solid Elastic, Ordinary,
Correspondence Elastic/Plastic, Schädigung Critical Stretch und Energy Release, Thermik, Kontakt; Löser statisch und Verlet.

## Leitidee: PeriLab als roter Faden

1. **Jedes Seminar folgt dem Dreischritt „von Hand → PeriLab → Vergleich“.**
   Eine kleine Handrechnung (wenige Punkte, nachprüfbar), dasselbe Modell in PeriLab, dann Vergleich mit
   Handrechnung, analytischer Lösung oder FEM. So bleibt PeriLab keine Blackbox.
2. **Ein Modell wächst über das Semester:** Stab (1D) → Platte (2D, elastisch) → Platte mit Riss → Bruchprobe
   (CT/DCB) → Projektgeometrie (L-Form, Anisotropie). Jedes Seminar ändert die Eingabe der Vorwoche nur an
   wenigen Stellen.
3. **Studierende schreiben die Eingaben selbst:** Netz als Textdatei (`x y block_id volume`) mit einem kleinen
   Julia-Skript erzeugen, Knotensets und YAML selbst aufsetzen; vorgegeben wird nur ein Gerüst.
4. **Auswertung reproduzierbar:** ParaView für Bilder, ein kurzes Julia-Skript für Zahlen (Kraft-Weg-Kurve,
   Verschiebung am Rand, Rissspitze). Lösungen im Seminar enthalten die Zahlen, die PeriLab tatsächlich liefert.

## Trennung Vorlesung / Seminar (Skill-Regel)

| Neu | Inhalt | aus |
|---|---|---|
| `pd_v01_nonlocal` | Nichtlokalität, Motivation, PD-Idee, Software-Überblick | `pd_01` ohne Seminar-/Projektfolien |
| `pd_v02_formulations` | BB, OSB, NOSB, Correspondence, Horizont | `pd_02` ohne Übungen |
| `pd_v03_damage` | Bindungsbruch, kritische Dehnung aus $G_c$, Energiefreisetzung, Rissverlauf | neu |
| `pd_v04_numerics` | Diskretisierung, $m = \delta/\Delta x$, Oberflächeneffekt, statisch vs. explizit, stabiler Zeitschritt | neu |
| `pd_v05_multiphysics` | Anisotropie, Thermik, Kontakt, FEM-Kopplung (Auswahl) | neu |
| `pd_s01` … `pd_s14` | 14 Seminare wie unten | `pd_03` → `pd_s03_bar`, Übungen aus `pd_02` → `pd_s05`–`pd_s07` |

PeriLab-Dateien je Seminar in `pd_sNN/assets/perilab/` (Netzskript, YAML-Gerüst, Auswerteskript), auf der
Seminarseite verlinkt zum Herunterladen.

## Seminarfolge (14 Seminare)

Vier Blöcke: Werkzeug (S01–S02) · Elastizität (S03–S08) · Löser und Bruch (S09–S12) · Projekt (S13–S14).
Jede Zeile = ein Termin mit Dreischritt; das PeriLab-Modell baut auf dem der Vorwoche auf.

| Nr. | Thema | Von Hand | PeriLab | Vergleich / Erkenntnis |
|---|---|---|---|---|
| S01 | Setup und erster Lauf | YAML-Aufbau lesen: welcher Block steuert was? | Installation, `PeriLab.get_examples()`, Dogbone rechnen, ParaView | Ergebnisgrößen finden und darstellen |
| S02 | Netz und Eingabe | Volumina, Nachbarn bei Horizont $\delta$ für ein 5×5-Gitter zählen | eigenes Julia-Skript: Textnetz (`x y block_id volume`), Knotensets | Nachbarzahl aus PeriLab = Handzählung |
| S03 | Stab 1D, bond-based | Mikromodul $c$, Dehnung, Bindungskraft (Inhalt `pd_03`) | Stab statisch mit Verschiebungsrand | Endverschiebung vs. $FL/EA$ |
| S04 | Steifigkeitsmatrix und FEM-Vergleich | PD-Steifigkeitsmatrix 1D aufstellen, mit FEM-Stabmatrix vergleichen | Stab mit verschiedenen $\delta$; Beispiel `FEM_Bar` | Grenzfall $\delta \to \Delta x$ = FEM |
| S05 | Diskretisierung und Oberflächeneffekt | Fehlende Nachbarn am Rand → Steifigkeitsverlust abschätzen | Konvergenz über $m = \delta/\Delta x$ und $\Delta x$ | Oberflächeneffekt sichtbar, Wahl von $m$ |
| S06 | Platte 2D, bond-based | Mikromodul 2D, Querkontraktion | Zugplatte, verschiedene $\nu$ | BB nur $\nu = 1/3$ (2D) – warum? |
| S07 | Ordinary state-based | Dilatation, Parameter (Übung 2 aus `pd_02`) | gleiche Platte mit PD Solid Elastic | beliebiges $\nu$, Vergleich mit Analytik |
| S08 | Correspondence | Deformationsgradient, Formfunktion (Übungen 3–4 aus `pd_02`) | gleiche Platte, Correspondence Elastic, Nullenergie-Kontrolle | Nullenergiemoden mit/ohne Kontrolle |
| S09 | Löser: statisch vs. explizit | stabiler Zeitschritt, Wellengeschwindigkeit $\sqrt{E/\rho}$ | Stab mit Stoß, Verlet | Laufzeit der Welle vs. Handrechnung; Zeitschritt zu groß → instabil |
| S10 | Schädigung I: kritische Dehnung | $s_c$ aus $G_c$, $E$, $\delta$ | Platte mit Vorriss, Critical Stretch | Risseinleitung, Abhängigkeit von Netz und $\delta$ |
| S11 | Schädigung II: Energiefreisetzung | Energie pro Bindung, Vergleich mit $s_c$ | gleiche Platte, Energy Release; Rissverzweigung bei hoher Rate | Unterschiede der Kriterien |
| S12 | Bruchmechanik-Benchmark | $G$, $K_I$ aus LEFM für CT/DCB | Compact_Tension oder DCB, Kraft-Weg-Kurve | Bruchlast vs. LEFM |
| S13 | Projekt: Aufbau und Betreuung | Projektrechnung planen (Geometrie, $\Delta x$, $\delta$, Last) | eigenes Modell aufsetzen, erste Läufe | Plausibilitätsprüfung mit S03–S12 |
| S14 | Projekt: Vorstellung | – | Ergebnisse | Vortrag, Diskussion; Abgabe YAML, Netzskript, Exodus, kurzer Bericht |

Puffer/Wahl statt S11 oder S12, falls gewünscht: Anisotropie (Faserwinkel, Verbindung zu
`Faserverbundwerkstoffe`), Plastizität (Correspondence Plastic), Thermik/Additive, Kontakt.

Projektthemen (aus `pd_01`): (1) Bruch einer L-Form – Einfluss des Eckradius und der Formulierung;
(2) anisotropes Versagen – Rissweg in Abhängigkeit vom Faserwinkel (Verbindung zu `Faserverbundwerkstoffe`).

## Offene Entscheidungen

- [ ] Projekt als Prüfungsleistung? Projekt nur in S13–S14 oder schon ab S10 begleitend?
- [ ] PeriLab-Version festlegen (installiert 1.0.6; aktuelle Version prüfen) und in einer `Project.toml`/`Manifest.toml`
      für die Studierenden einfrieren; Modellnamen der Folien (z. B. „Bond-based Elastic“) daran anpassen
- [ ] Rechner: eigene Laptops, Rechnerpool oder vorbereitete Umgebung (Container/JupyterHub)
- [ ] Netzerzeugung nur mit Julia oder auch Python erlauben
- [ ] Umbenennung `pd_01`–`pd_03` nach Schema oben (ändert URLs/QR-Codes)

## Nächste Schritte nach Freigabe

1. PeriLab-Version festlegen, Modelle S01–S12 lokal rechnen und Ergebniszahlen festhalten.
2. Ordner umbenennen, `pd_01`/`pd_02` trennen (Übungen → Seminare).
3. Seminare S01–S14 als Foliensätze mit Aufgaben, Lösungen und PeriLab-Dateien anlegen (blockweise).

## Stand 2026-12-17

- Alle Decks v01–v05 und s01–s14 geschrieben, check.py: 0 Fehler.
- PeriLab 1.0.6 braucht Julia 1.10 (`julia +1.10`); nur Verlet-Solver → Statik = Rampe + Haltephase + Dämpfung.
- Bug: `Critical_Stretch.jl` Zeile 66 `for jID in nneighbors[iID]` prüft nur eine Bindung → Seminar 10 thematisiert das.
- Offen: Critical Energy liefert Bruchlasten 1,3–2 × über LEFM (SENT 435 N vs. 220–270 N; DCB-Rissstart bei 0,68 mm vs. 0,34–0,51 mm). Kalibrierung prüfen.
- CSV-Kopfzeile der Compute-Klassen in falscher Reihenfolge (Forcey/Forcex vertauscht).
