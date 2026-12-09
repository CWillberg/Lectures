# Engineering Mechanics — Seminar Plan (Statics)

Working plan for `Engineering_Mechanics/e_01` … `e_12` (renumbered 2026-12-08). Not a slide deck (not built by GitHub Pages) — internal reference only. Update the status checklist as seminars are completed.

## Topics, folders, exercise counts

Reordered 2026-10-31 at the professor's request (see status log). The course now runs to **14** seminars (`e_01`…`e_14`; 2026-11-23: e_07 calculation practice inserted, former e_07–e_12 moved to e_08–e_13); Note (2026-11-23): the existing folders differ from this table from e_11 on - e_11 = Internal Forces III, e_12 = Second moment of area, e_13 = Normal and bending stress; an "Internal forces II" deck does not exist yet, so e_14 is still missing.

| # | Folder | Topic | Exercises (with full solutions) |
|---|--------|-------|----------------------------------|
| 1 | `e_01` | Concurrent force system (*zentrales Kraftsystem*) | 4 |
| 2 | `e_02` | General force system (*allgemeines Kraftsystem*) | 4 |
| 3 | `e_03` | Equilibrium & support reactions | 4 |
| 4 | `e_04` | **Worked examples** — equilibrium/support-reaction practice (basis: e_03) + distributed loads → equivalent resultant (inserted here, not later). No new theory. Solutions show the Schnittbild (free-body diagram) explicitly as its own figure. | 4 |
| 5 | `e_05` | Trusses & frames I (*Stabtragwerke*) — introduction + method of joints, examples | 3 (of 6 total across e_05+e_06) |
| 6 | `e_06` | Trusses & frames II — **method of sections** (Ritterschnittverfahren), *Stäbe* | 3 (of 6 total across e_05+e_06) |
| 7 | `e_07` | **Trusses III — calculation practice** (no new theory): exam truss (WS 2026, task 5) in 5 variations, tasks only, no solutions; all lengths, angles and forces given | 5 |
| 8 | `e_08` | Hinges in beams (*Gelenkbalken*) — introduction | 3 |
| 9 | `e_09` | Introduction to internal forces and moments (*innere Kräfte*) | 3 |
| 10 | `e_10` | Internal forces II | 4 |
| 11 | `e_11` | Internal forces III — exam practice (tasks only) | 5 |
| 12 | `e_12` | Second moment of area (*Flächenträgheitsmoment*) — theory + practice | 4 |
| 13 | `e_13` | Bending stress (*Biegespannungen*) — theory + practice | 4 |
| 14 | `e_14` | Review (*Wiederholung*) — theory summary + 5 exam-type exercises with solutions | 5 |

**2026-12-08 renumbering:** "Hinges — worked calculations" (old e_09) deleted; e_10→e_09, e_11→e_10, e_12→e_11, e_13→e_12 (folders, seminar and exercise numbers, QR links, Pages workflow). Figure files keep their old names (`em_s09_*` in e_09, `em_s11_*` in e_10, `em_s12_*` in e_11).

Exercise counts for e_08–e_13 were not explicitly given by the professor — defaulted to 3–4 to match the stated pattern; flag for review if a different count is wanted. "Distributed loads, beams & supports" (originally its own seminar) was folded into `e_04` as a worked example rather than kept as a separate slot.

## Constraints given for internal-force seminars (e_08–e_10)

- Maximum 3 load regions/segments per problem
- 2D only, all geometry/loads **collinear** (straight beams only, no frames)
- Diagrams go up to the **bending moment** ($M_b$) — no normal-force/torsion diagrams unless directly relevant

## Layout pitfall (learned in e_01 — avoid in e_02–e_12)

On a `bg right fit` slide (narrow ~570px text column), a single H1 line that wraps to 2+ lines overlaps the body text below it (the H1 appears to be positioned without reserving space for wrapped lines). Fix: use only the short `# Exercise N.N` heading (always 1 line) - **no `## Subtitle` under it** (2026-11-30: professor: costs too much space); the problem text already describes the setup. Keep any table on such a slide to short, single-line cell contents — a wrapping 5-row table can overflow the slide bottom.

## Support-symbol convention (established in e_03, reuse wherever a support/Lager appears)

Any figure introducing a support type shows **two stacked parts**: the physical **model** (support symbol attached to the body) on top, then a small accent-colored arrow labeled *"freigeschnitten"*, then the **free-body equivalent** below (just a point with its reaction force(s)/moment — no support symbol). Support catalogue used: Loslager (1: F⊥), Festlager (2: Fx,Fy), Einspannung (3: Fx,Fy,M), Führung/sliding guide (2: one force ⊥ to slide direction + M, in either orientation), Pendelstütze (1: force along the strut, drawn at a genuine angle φ, not just vertical/horizontal).

## Theory-intro pattern (established in e_01, reuse where relevant)

- Open the theory section with **Newton's second law** ($\vec F = m\vec a$) as the motivating principle, showing equilibrium as the $\vec a = 0$ special case
- Add a **concept sketch** for any new type of force system being introduced (e.g. concurrent-force fan diagram in e_01)
- Present the **angle/trigonometric method** and the **vector method** side by side (cols-2) as two equally valid solution routes wherever both apply

## Internal forces - formal conventions (2026-12-08, all seminars e_09-e_11, e_13, e_14)

- **N is always part of the solution**: in every region the three conditions sum F_x = 0 -> N, sum F_y = 0 -> V, sum M_S = 0 -> M (S = cut point), also when N = 0; diagrams always show N, V and M
- Regions start at every support, point load and start/end of a distributed load; region i has its own coordinate **x_i** from its left border (0 <= x_i <= l_i), shown in the problem sketch
- Always the **left part** is cut free; positive N to the right (tension), V downwards, M counterclockwise on that face (figure in e_09)
- Exam-practice beams (e_11): exactly **two regions**
- Generated with `beamfig.py` (mechanics, TikZ, equations) and `emdeck.py`; edit `e_XX/gen_deck.py`, not `index.md`

## Content conventions (per seminar file)

- (2026-12-01) **Solution slides show exactly the free-body diagram the equations use** - not the problem sketch or a "solved" picture. FBD rules: body only (no support symbols), every reaction drawn in its assumed positive direction and named exactly as in the equations ($A_x$, $A_y$, $M_A$, $G_x$, $S$ ...), transferred hinge/joint forces drawn with their actual direction and value, every lever arm of a moment equation dimensioned, moment reference point marked (accent circle). One slide = one free body (whole structure, one segment, one joint or one cut part); a slide that needs a second free body is split. Sources: `e_XX/assets/em_sXX_fbd.tex`, each picture preceded by `%% PNG: <name>`.

- (2026-11-30) **Equations are never shrunk**: no `<style scoped>section{font-size:..}</style>` on slides with display math, and no equation wider than the text column (Marp auto-scales it down). Break long equations into 2 lines with `\begin{aligned}` (break before `\Rightarrow` / between `\qquad`-separated results); if the slide then overflows, split it into two slides with the same `bg right` figure.
- (2026-11-30) **Dimension lines use double arrows** (`dimline` style = `dim` + `Stealth`-`Stealth`); single-headed `dim` is only for angle arcs and leaders. Distributed loads (`\qarrows`) must end on the beam line.

- Each exercise: problem statement **with a figure**, immediately followed by a full step-by-step worked solution (not just an answer).
- Figures: TikZ, compiled via the local TinyTeX pipeline (`lualatex` → PDF → PyMuPDF → PNG), same visual style/colors as `assets/Figures/werkstoffeigenschaften.png` (mainblue `#001158`, accent `#8592bc`, lightaccent `#e7e9f2`).
- Figures stored **per seminar** in `e_XX/assets/<name>.png` (flat, no `Figures` subfolder — matches the `composites_01/assets/` convention used elsewhere in the repo), referenced as `./assets/<name>.png` from that seminar's `index.md`.
- TikZ sources kept alongside the PNGs (`.tex` next to `.png`) for later edits.
- Language: English.
- Replaces the earlier generic Statics+Dynamics placeholder topics — e_01–e_12 titles/headers/QR text need updating to match this table.

## Status

- [x] e_01 — Concurrent force system (4 exercises: cable/ring, resultant of 3 forces, block on incline, boom & cable)
- [x] e_02 — General force system (4 exercises: parallel-force resultant, force-couple equivalent, pin+couple equilibrium, force+couple → single force)
- [x] e_03 — Equilibrium & support reactions (Loslager/Festlager/Einspannung/Führung(2 variants)/Pendelstütze — each shown as model + freigeschnittenes Freikörperbild; Freischneiden; 1 concurrent + 4 general-system exercises, all statically determinate)
- [x] e_04 — Worked examples (4 exercises: beam with two point loads, cantilever + applied couple, beam with full UDL + point load, beam with partial UDL + link support; every solution shows a dedicated Schnittbild figure)
- [x] e_05 — Trusses I (truss idealization, two-force members, m+r=2j, method of joints, zero-force-member rules; 3 exercises: symmetric apex-load triangle, off-centre 2-triangle truss with a confirmed zero-force member, triangle with a horizontal joint load)
- [x] e_06 — Trusses II (method of sections / Ritterschnittverfahren; moment-centre trick and the parallel-chords ΣF shortcut; 3 exercises, all on the same 5-joint Warren truss: symmetric load/right-portion cut, asymmetric load/left-portion cut, and a ΣFy-only shortcut on the first cut; plus a method-of-joints comparison of 6.1 and two exam-type exercises: 6.4 wall-mounted cantilever truss, 6.5 four-panel Pratt bridge truss with zero-force member)
- [x] e_07 — Trusses III, calculation practice (inserted 2026-11-23; exam truss A-B-C-D with members 1-5 in 5 variations: loads at C, extra load at D, inclined load at D, supports swapped, rectangular b≠h with inclined load; tasks only)
- [x] e_08 — Hinges in beams, introduction (hinge vs. rigid joint vs. support, cut-at-the-hinge procedure; 3 exercises, all single-hinge: fixed+hinge+roller+overhang, pin+roller+hinge+roller, fixed+hinge+full-span UDL)
- [x] ~~Hinges in beams, worked calculations~~ — deleted 2026-12-08 (professor)
- [x] e_09 — Introduction to Internal Forces and Moments (rebuilt 2026-12-08, generated by `e_09/gen_deck.py`): positive N/V/M on both cut faces, regions with coordinates x_i, procedure; 9.1 point load (2 regions), 9.2 cantilever (fixed support, 1 region, M_A), 9.3 full UDL
- [x] e_10 — Internal forces II (rebuilt 2026-12-08, `e_10/gen_deck.py`): 4 exercises with full solutions, 10.1 two point loads (3 regions), 10.2 partial UDL (2), 10.3 overhang (2), 10.4 UDL + point load (3)
- [x] e_11 — Internal forces III, exam practice (rebuilt 2026-12-08, `e_11/gen_deck.py`): 5 variations, **each with exactly two regions** (x_1, x_2 in the sketch), tasks only. Solutions (instructor):
  - 11.1 (q = 2 full, F = 6 at 2 m): A_y = 10 kN, B_y = 8 kN; M_max = 16 kNm at x = 2 m; N = 0
  - 11.2 (q = 2 on 0-3 m, F = 4 at 3 m, L = 6): A_y = 6.5 kN, B_y = 3.5 kN; M_max = 10.5 kNm at x = 3 m; N = 0
  - 11.3 (overhang, q = 2 on 0-5, F = 4 at tip): A_y = 3.4 kN, B_y = 10.6 kN; |M|max = 8 kNm (hogging) at B; N = 0
  - 11.4 (F = 6 kN at 3 m, 60 deg; q = 1.5 on 3-8 m): A_x = -3 kN, A_y = 5.59 kN, B_y = 7.1 kN; M_max = 16.83 kNm at x = 3.26 m; N = 3 kN (tension) in region 1, 0 in region 2
  - 11.5 (roller A, pin B; H = 4 kN horizontal to the left at A; F = 4 kN at 2 m, 60 deg; q = 3 on 2-6 m): A_y = 6.31 kN, B_x = 2 kN, B_y = 9.15 kN; M_max = 13.97 kNm at x = 2.95 m; N = 4 kN (tension) in region 1, 2 kN in region 2
- [x] e_12 — Second moment of area (2026-12-08): definition, standard shapes, Steiner, composite sections; 12.1 rectangle upright/flat (ratio 9), 12.2 T-section (z_S = 32.2 mm from top, I = 3.14e6 mm^4), 12.3 I-beam by subtraction (22.9e6 mm^4, 19x a square of equal area), 12.4 tube vs solid shaft of equal area (ratio 3.5)
- [x] e_13 — Bending stress (2026-12-08): sigma = M z / I, neutral axis, W, design, N + M; 13.1 simply supported beam 60x120 (69.4 / 138.9 MPa), 13.2 cantilever round bar (d = 80 mm), 13.3 T-section of 12.2 (-20.5 / +43.1 MPa), 13.4 rectangle with N and M (+52.5 / -22.5 MPa)
- [x] e_14 — Review (2026-12-08): theory slides 1-5 (equilibrium/supports, trusses, hinges, internal forces, cross-section and stress); 14.1 lamp on two cables (S1 = 366 N, S2 = 448 N), 14.2 triangular truss (S1 = S2 = -7.07 kN, S3 = 5 kN), 14.3 hinge beam (B_y = G_y = A_y = 3 kN, M_A = 9 kNm), 14.4 overhang beam with full UDL (A_y = 3, B_y = 9 kN, M_field = 2.25, M_B = -4 kNm), 14.5 sizing of 14.4 (h = 70 mm)

### 2026-10-31 reorder log

Professor moved the sequence around in conversation: e_04 becomes a pure practice seminar (no new theory) reusing e_03's support/equilibrium content, with distributed-load-to-resultant added as this week's new worked example rather than deferred to a later "distributed loads" seminar. Trusses (old e_04/e_05) shift to e_05/e_06. Hinges (old e_07) splits into an intro seminar (e_07) and a calculation-practice seminar (e_08). Internal forces I–III and the remaining old topics (2nd moment of area, normal/bending stress) all shift back by one slot accordingly, extending the course to 13 seminars.
