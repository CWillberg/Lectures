# Bildauflösung aller Foliensätze

Erzeugt mit `tools/lecture/aufloesung.py`. Geprüft: 164 Foliensätze, 1397 Rasterbilder (SVG, QR-Codes, ORCID-Logos ausgenommen).

**Faktor** = angezeigte Breite auf der 1280-px-Folie / echte Bildbreite (bei hochskalierten Dateien die geschätzte Ursprungsbreite). Über 1 wird das Bild vergrößert: 1–1,5 leicht unscharf · 1,5–2,5 verpixelt · über 2,5 stark verpixelt. Auf einem Full-HD-Beamer ist alles 1,5-mal stärker vergrößert.

**TikZ?** = Diagramm/Skizze (viel Weiß) – neu zeichnen mit TikZ/matplotlib. **prüfen** = wenige Grautöne, Skizze mit Hintergrund oder Schliffbild – von Hand entscheiden. **Foto** = höher aufgelöste Quelle suchen.

## Übersicht

| Bewertung | Anzahl | davon Diagramm/Skizze |
|---|---|---|
| stark verpixelt | 16 | 1 |
| verpixelt | 65 | 1 |
| leicht unscharf | 226 | 133 |

### Nach Reihe (verpixelt + stark verpixelt)

| Reihe | Bilder | davon Diagramm/Skizze |
|---|---|---|
| Werkstofftechnik_1 | 17 | 0 |
| MTI | 15 | 0 |
| Faserverbundwerkstoffe | 9 | 0 |
| stream_material_science | 7 | 0 |
| Werkstofftechnik_2 | 6 | 2 |
| Berufsschule | 4 | 0 |
| GJU_mat_introduction | 4 | 0 |
| FractureFatigue | 3 | 0 |
| material_science_de_lecture_04 | 3 | 0 |
| Peridynamics | 2 | 0 |
| gju_research | 2 | 0 |
| Berufungsvorlesung | 1 | 0 |
| Engineering_Mechanics | 1 | 0 |
| Faserverbund_01 | 1 | 0 |
| Faserverbund_02 | 1 | 0 |
| Leichtbau_02 | 1 | 0 |
| composites_02 | 1 | 0 |
| fracture_and_fatigue_01 | 1 | 0 |
| material_science_de_lecture_01 | 1 | 0 |
| material_science_de_lecture_05 | 1 | 0 |

## Nach Datei (verpixelt + stark verpixelt) – Arbeitsliste

Sortiert: erst Diagramme/Skizzen (neu zeichnen mit TikZ/matplotlib), dann Fotos (höher aufgelöste Quelle suchen); innerhalb nach Faktor. *Verwendungen* = Foliensatz:Folie.

| Datei | Datei-px | echt | max. Faktor | Typ | Verwendungen |
|---|---|---|---|---|---|
| `Werkstofftechnik_2/wst2_mb_v09_doe/assets/zugpruefmaschine.png` | 442x299 | 221 | 2.9 | **TikZ?** | wst2_mb_v09_doe:4 |
| `Werkstofftechnik_2/wst2_mb_v13_zfp/assets/Abb3.7s.png` | 353x184 | 235 | 2.1 | **TikZ?** | wst2_mb_v13_zfp:22 |
| `assets/Figures/integral.png` | 339x494 | 169 | 3.8 | prüfen | Berufsschule:25, GJU_mat_introduction:73 |
| `assets/Figures/Bohrungen.png` | 458x545 | 229 | 2.8 | prüfen | composites_v05_fertigung:57, mti_ft_13:89, mti_ft_16:41, wst_mb_11:89, wst_mb_12:33 |
| `assets/Figures/FKV/hohlfasern.png` | 496x371 | 248 | 2.6 | prüfen | composites_v02_fasern:43, composites_02:43 |
| `Faserverbundwerkstoffe/composites_v05_fertigung/assets/justierschrauben.png` | 1047x695 | 698 | 1.6 | prüfen | composites_v05_fertigung:9 |
| `assets/Figures/FKV/quadratische_anordnung.png` | 332x316 | 332 | 1.5 | prüfen | composites_v08_mikromechanik:8 |
| `assets/Figures/wind_quer.png` | 515x147 | 343 | 3.7 | Foto | Berufsschule:25, GJU_mat_introduction:73 |
| `Faserverbundwerkstoffe/composites_v11_schaeden/assets/modelWelligkeit.png` | 686x319 | 686 | 2.9 | Foto | composites_v11_schaeden:14 |
| `assets/Figures/FKV_struktur.png` | 1277x1265 | 425 | 2.7 | Foto | Leichtbau_02:1, wst_mb_12:1, wst2_mb_v11_faserverbund:12, wst2_mb_v11_faserverbund:13, fracture_and_fatigue_01:1 |
| `assets/Figures/Testpyramide.png` | 1231x795 | 307 | 2.6 | Foto | gesamtvortrag:45, composites_v12_fuegen_1:4, FF_PD:5, mti_ft_11:12, pd_01:6, wst_mb_09:12 (+3) |
| `assets/Figures/abloesung_klebung.png` | 515x490 | 257 | 2.5 | Foto | mti_ft_13:88, mti_ft_16:40, wst_mb_11:88, wst_mb_12:32 |
| `assets/Figures/crack.jpg` | 693x301 | 693 | 2.4 | Foto | Berufsschule:1, Faserverbund_01:1, Faserverbund_02:1, GJU_mat_introduction:1, mti_ft_13:2, mti_ft_13:94 (+5) |
| `assets/Figures/ledeburit_gefuege.png` | 860x604 | 430 | 2.4 | Foto | mti_ft_06:93, wst_mb_06:43, wst_mb_06:44, stream_wst_06:41, stream_wst_06:43 |
| `assets/Figures/formwerkzeug.png` | 544x362 | 362 | 2.1 | Foto | Berufsschule:18, composites_v05_fertigung:6, GJU_mat_introduction:61, mti_ft_13:79, mti_ft_16:30, wst_mb_11:79 (+1) |
| `Faserverbundwerkstoffe/composites_v11_schaeden/assets/makroschaden.png` | 608x577 | 202 | 2.1 | Foto | composites_v11_schaeden:6 |
| `assets/Figures/KIC.png` | 607x405 | 404 | 1.9 | Foto | mti_ft_11:10, wst_mb_09:10, material_science_de_lecture_04:9, stream_wst_09:10 |
| `assets/Figures/perilitisches_gefuege.png` | 756x761 | 378 | 1.9 | Foto | mti_ft_06:91, wst_mb_06:37, wst_mb_06:38, stream_wst_06:36, stream_wst_06:37 |
| `Faserverbundwerkstoffe/composites_v11_schaeden/assets/poren.png` | 860x448 | 573 | 1.8 | Foto | composites_v11_schaeden:12 |
| `assets/Figures/Poren.png` | 550x293 | 366 | 1.7 | Foto | mti_ft_13:90, mti_ft_16:42, mti_ft_16:43, wst_mb_12:34, wst_mb_12:35 |
| `Werkstofftechnik_2/wst2_mb_v13_zfp/assets/Abb13.18d.png` | 755x256 | 377 | 1.7 | Foto | wst2_mb_v13_zfp:49 |
| `Werkstofftechnik_2/wst2_mb_v13_zfp/assets/Abb13.9d.png` | 755x262 | 377 | 1.7 | Foto | wst2_mb_v13_zfp:49 |
| `Engineering_Mechanics/e_01/assets/em_s01_concept_sketch.png` | 1144x1126 | 381 | 1.7 | Foto | e_01:5 |
| `assets/Figures/cracksurfaces_PMMA.png` | 869x327 | 579 | 1.7 | Foto | FF_PD:4, FF_numerics_PD:5, pd_01:5, gju_research:6 |
| `assets/Figures/filter.png` | 1145x677 | 572 | 1.6 | Foto | material_science_de_lecture_04:24 |

# Alle Stellen nach Reihe (Faktor > 1)

## Berufsschule

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| Berufsschule | 25 | `integral.png` | 339x494 | 169 | 640 | 3.8 | stark verpixelt | prüfen |
| Berufsschule | 25 | `wind_quer.png` | 515x147 | 343 | 1280 | 3.7 | stark verpixelt | Foto |
| Berufsschule | 1 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| Berufsschule | 18 | `formwerkzeug.png` | 544x362 | 362 | 640 | 1.8 | verpixelt | Foto |
| Berufsschule | 8 | `faservergleich.png` | 1048x339 | 698 | 1048 | 1.5 | leicht unscharf | prüfen |
| Berufsschule | 19 | `gewebearten.png` | 463x522 | 463 | 576 | 1.2 | leicht unscharf | **TikZ?** |
| Berufsschule | 20 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| Berufsschule | 21 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| Berufsschule | 2 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| Berufsschule | 4 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| Berufsschule | 5 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| Berufsschule | 22 | `wickeln.png` | 784x508 | 522 | 576 | 1.1 | leicht unscharf | Foto |
| Berufsschule | 23 | `autoklav.png` | 575x672 | 575 | 576 | 1.0 | leicht unscharf | Foto |

## Berufungsvorlesung

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| forschungsstrategie | 6 | `wellen_simfem.png` | 2881x1183 | 800 | 1140 | 1.4 | leicht unscharf | **TikZ?** |
| forschungsstrategie | 8 | `enerkite_system.jpg` | 1024x636 | 512 | 640 | 1.2 | leicht unscharf | **TikZ?** |
| gesamtvortrag | 45 | `Testpyramide.png` | 1231x795 | 307 | 639 | 2.1 | verpixelt | Foto |
| gesamtvortrag | 32 | `impact.png` | 1671x742 | 800 | 1140 | 1.4 | leicht unscharf | Foto |
| gesamtvortrag | 34 | `wellen_simfem.png` | 2881x1183 | 800 | 1140 | 1.4 | leicht unscharf | **TikZ?** |
| gesamtvortrag | 37 | `enerkite_system.jpg` | 1024x636 | 512 | 640 | 1.2 | leicht unscharf | **TikZ?** |
| gesamtvortrag | 1 | `image.png` | 982x709 | 982 | 997 | 1.0 | leicht unscharf | Foto |
| persoenliche_vorstellung | 1 | `image.png` | 982x709 | 982 | 997 | 1.0 | leicht unscharf | Foto |

## Engineering_Mechanics

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| e_01 | 5 | `em_s01_concept_sketch.png` | 1144x1126 | 381 | 640 | 1.7 | verpixelt | Foto |
| e_05 | 21 | `em_s05_ex3_jointB.png` | 522x566 | 522 | 640 | 1.2 | leicht unscharf | Foto |
| e_05 | 17 | `em_s05_ex2_jointC.png` | 532x554 | 532 | 640 | 1.2 | leicht unscharf | Foto |
| e_05 | 12 | `em_s05_ex1_jointB.png` | 463x625 | 463 | 533 | 1.2 | leicht unscharf | Foto |
| e_05 | 18 | `em_s05_ex2_jointD.png` | 635x633 | 635 | 640 | 1.0 | leicht unscharf | Foto |
| e_06 | 32 | `em_s06_ex5_jointG.png` | 562x546 | 562 | 640 | 1.1 | leicht unscharf | Foto |
| e_06 | 12 | `em_s06_cmp_jointE.png` | 504x601 | 504 | 512 | 1.0 | leicht unscharf | Foto |

## Faserverbund_01

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| Faserverbund_01 | 1 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |

## Faserverbund_02

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| Faserverbund_02 | 1 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |

## Faserverbundwerkstoffe

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| Faserverbundwerkstoffe | 9 | `Masseverteilung.png` | 1170x637 | 780 | 1024 | 1.3 | leicht unscharf | **TikZ?** |
| Faserverbundwerkstoffe | 4 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| Faserverbundwerkstoffe | 12 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| Faserverbundwerkstoffe | 13 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| composites_v01_einfuehrung | 9 | `Masseverteilung.png` | 1170x637 | 780 | 1024 | 1.3 | leicht unscharf | **TikZ?** |
| composites_v01_einfuehrung | 4 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| composites_v01_einfuehrung | 12 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| composites_v01_einfuehrung | 13 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| composites_v02_fasern | 43 | `hohlfasern.png` | 496x371 | 248 | 640 | 2.6 | stark verpixelt | prüfen |
| composites_v02_fasern | 98 | `fliesshilfe.png` | 569x215 | 569 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v02_fasern | 36 | `phWert_einfluss.png` | 576x421 | 576 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v02_fasern | 75 | `chemikalienbestAramid.png` | 581x376 | 581 | 639 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v02_fasern | 34 | `temperatureinfluss.png` | 605x423 | 605 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v03_matrix | 21 | `geparktes_auto.png` | 593x211 | 593 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v04_halbzeuge | 68 | `Garngemisch.png` | 656x495 | 437 | 640 | 1.5 | leicht unscharf | prüfen |
| composites_v04_halbzeuge | 33 | `autoklav.png` | 575x672 | 575 | 616 | 1.1 | leicht unscharf | Foto |
| composites_v04_halbzeuge | 52 | `LWTR.png` | 609x330 | 609 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v05_fertigung | 57 | `Bohrungen.png` | 458x545 | 229 | 640 | 2.8 | stark verpixelt | prüfen |
| composites_v05_fertigung | 6 | `formwerkzeug.png` | 544x362 | 362 | 768 | 2.1 | verpixelt | Foto |
| composites_v05_fertigung | 9 | `justierschrauben.png` | 1047x695 | 698 | 1084 | 1.6 | verpixelt | prüfen |
| composites_v05_fertigung | 22 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| composites_v05_fertigung | 34 | `vakuumdifferenzverfahren.png` | 1220x764 | 813 | 896 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v05_fertigung | 2 | `RTM_prozess_wiedemann.png` | 1185x1092 | 592 | 640 | 1.1 | leicht unscharf | Foto |
| composites_v05_fertigung | 25 | `autoklav.png` | 575x672 | 575 | 576 | 1.0 | leicht unscharf | Foto |
| composites_v06_ud_elastizitaet | 19 | `monoklin.png` | 535x487 | 535 | 640 | 1.2 | leicht unscharf | **TikZ?** |
| composites_v06_ud_elastizitaet | 10 | `Koordinaten.png` | 543x493 | 543 | 640 | 1.2 | leicht unscharf | **TikZ?** |
| composites_v06_ud_elastizitaet | 20 | `orthotropie_koordinaten.png` | 434x446 | 434 | 448 | 1.0 | leicht unscharf | **TikZ?** |
| composites_v08_mikromechanik | 8 | `quadratische_anordnung.png` | 332x316 | 332 | 512 | 1.5 | verpixelt | prüfen |
| composites_v08_mikromechanik | 47 | `ondulation_RVE.png` | 1245x588 | 622 | 762 | 1.2 | leicht unscharf | **TikZ?** |
| composites_v08_mikromechanik | 4 | `UD_verbund_schnitt.png` | 913x650 | 456 | 512 | 1.1 | leicht unscharf | prüfen |
| composites_v08_mikromechanik | 47 | `mikroskop_gewebe.png` | 463x125 | 463 | 512 | 1.1 | leicht unscharf | Foto |
| composites_v08_mikromechanik | 47 | `gewebe_FEM.png` | 262x437 | 262 | 281 | 1.1 | leicht unscharf | Foto |
| composites_v08_mikromechanik | 21 | `matrix_risse_thermisch.png` | 847x364 | 847 | 896 | 1.1 | leicht unscharf | Foto |
| composites_v08_mikromechanik | 4 | `FKV_struktur.png` | 1277x1265 | 425 | 448 | 1.1 | leicht unscharf | Foto |
| composites_v10_auslegung | 9 | `gelochte_scheibe.png` | 1744x953 | 799 | 896 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v10_auslegung | 42 | `components.png` | 717x330 | 717 | 768 | 1.1 | leicht unscharf | Foto |
| composites_v10_auslegung | 46 | `skin_thickness.png` | 1195x233 | 1195 | 1280 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v10_auslegung | 46 | `hypersizer_Loads.png` | 913x516 | 608 | 640 | 1.1 | leicht unscharf | Foto |
| composites_v10_auslegung | 40 | `design_workflow.png` | 737x430 | 737 | 768 | 1.0 | leicht unscharf | Foto |
| composites_v10_auslegung | 44 | `analyseprozess.png` | 1012x478 | 1012 | 1024 | 1.0 | leicht unscharf | **TikZ?** |
| composites_v10_auslegung | 45 | `versagenskriterien.png` | 1016x390 | 1016 | 1024 | 1.0 | leicht unscharf | **TikZ?** |
| composites_v11_schaeden | 14 | `modelWelligkeit.png` | 686x319 | 686 | 2000 | 2.9 | stark verpixelt | Foto |
| composites_v11_schaeden | 6 | `makroschaden.png` | 608x577 | 202 | 421 | 2.1 | verpixelt | Foto |
| composites_v11_schaeden | 12 | `poren.png` | 860x448 | 573 | 1024 | 1.8 | verpixelt | Foto |
| composites_v11_schaeden | 17 | `bohrungen.png` | 699x853 | 349 | 512 | 1.5 | leicht unscharf | Foto |
| composites_v11_schaeden | 15 | `afpschaden.png` | 1775x805 | 1066 | 1088 | 1.0 | leicht unscharf | Foto |
| composites_v12_fuegen_1 | 4 | `Testpyramide.png` | 1231x795 | 307 | 800 | 2.6 | stark verpixelt | Foto |
| composites_v12_fuegen_1 | 75 | `Abb22.38.png` | 791x260 | 527 | 791 | 1.5 | leicht unscharf | prüfen |
| composites_v12_fuegen_1 | 79 | `Abb22.42.png` | 1537x462 | 768 | 1140 | 1.5 | leicht unscharf | prüfen |
| composites_v12_fuegen_1 | 64 | `Abb22.26.png` | 589x193 | 589 | 793 | 1.3 | leicht unscharf | **TikZ?** |
| composites_v12_fuegen_1 | 16 | `Abb21.5.png` | 783x394 | 783 | 993 | 1.3 | leicht unscharf | **TikZ?** |
| composites_v12_fuegen_1 | 11 | `Abb21.2.png` | 615x401 | 615 | 766 | 1.2 | leicht unscharf | **TikZ?** |
| composites_v12_fuegen_1 | 20 | `Abb21.7.png` | 450x459 | 450 | 490 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v12_fuegen_1 | 17 | `Abb21.6.png` | 355x315 | 355 | 384 | 1.1 | leicht unscharf | **TikZ?** |
| composites_v12_fuegen_1 | 55 | `Abb22.16.png` | 515x420 | 515 | 527 | 1.0 | leicht unscharf | **TikZ?** |
| composites_v13_fuegen_2 | 17 | `Abb23.13.png` | 342x388 | 342 | 352 | 1.0 | leicht unscharf | **TikZ?** |

## FractureFatigue

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| FF_PD | 5 | `Testpyramide.png` | 1231x795 | 307 | 640 | 2.1 | verpixelt | Foto |
| FF_PD | 4 | `cracksurfaces_PMMA.png` | 869x327 | 579 | 956 | 1.7 | verpixelt | Foto |
| FF_PD | 4 | `crack.jpg` | 693x301 | 693 | 828 | 1.2 | leicht unscharf | Foto |
| FF_bonds | 51 | `dipol.png` | 556x316 | 556 | 640 | 1.2 | leicht unscharf | **TikZ?** |
| FF_bonds | 52 | `dipol.png` | 556x316 | 556 | 640 | 1.2 | leicht unscharf | **TikZ?** |
| FF_fracture_mechanics | 5 | `Bruchmoden.png` | 280x689 | 280 | 292 | 1.0 | leicht unscharf | **TikZ?** |
| FF_fracture_mechanics | 4 | `crack_concept.png` | 496x201 | 496 | 500 | 1.0 | leicht unscharf | **TikZ?** |
| FF_numerics_PD | 5 | `cracksurfaces_PMMA.png` | 869x327 | 579 | 956 | 1.7 | verpixelt | Foto |
| FF_numerics_PD | 5 | `crack.jpg` | 693x301 | 693 | 828 | 1.2 | leicht unscharf | Foto |
| FF_strength | 12 | `teppich.png` | 743x417 | 743 | 768 | 1.0 | leicht unscharf | **TikZ?** |

## GJU_mat_introduction

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| GJU_mat_introduction | 73 | `integral.png` | 339x494 | 169 | 640 | 3.8 | stark verpixelt | prüfen |
| GJU_mat_introduction | 73 | `wind_quer.png` | 515x147 | 343 | 1280 | 3.7 | stark verpixelt | Foto |
| GJU_mat_introduction | 1 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| GJU_mat_introduction | 61 | `formwerkzeug.png` | 544x362 | 362 | 640 | 1.8 | verpixelt | Foto |
| GJU_mat_introduction | 45 | `faservergleich.png` | 1048x339 | 698 | 1048 | 1.5 | leicht unscharf | prüfen |
| GJU_mat_introduction | 62 | `gewebearten.png` | 463x522 | 463 | 576 | 1.2 | leicht unscharf | **TikZ?** |
| GJU_mat_introduction | 63 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| GJU_mat_introduction | 65 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| GJU_mat_introduction | 35 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| GJU_mat_introduction | 41 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| GJU_mat_introduction | 42 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| GJU_mat_introduction | 67 | `wickeln.png` | 784x508 | 522 | 576 | 1.1 | leicht unscharf | Foto |
| GJU_mat_introduction | 69 | `autoklav.png` | 575x672 | 575 | 576 | 1.0 | leicht unscharf | Foto |

## Leichtbau_02

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| Leichtbau_02 | 1 | `FKV_struktur.png` | 1277x1265 | 425 | 726 | 1.7 | verpixelt | Foto |

## MTI

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| mti_ft_01 | 40 | `Normalspannung.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| mti_ft_01 | 42 | `Schubspannung.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| mti_ft_01 | 43 | `Kompression.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| mti_ft_01 | 16 | `material_verbrauch.png` | 800x650 | 800 | 886 | 1.1 | leicht unscharf | **TikZ?** |
| mti_ft_04 | 17 | `Haltepunkte_knickpunkte.png` | 946x354 | 946 | 1280 | 1.4 | leicht unscharf | **TikZ?** |
| mti_ft_04 | 4 | `einheitszelle.png` | 395x393 | 395 | 512 | 1.3 | leicht unscharf | **TikZ?** |
| mti_ft_04 | 55 | `Beispiel_plast.bmp` | 868x471 | 578 | 737 | 1.3 | leicht unscharf | **TikZ?** |
| mti_ft_04 | 26 | `amorph.png` | 841x545 | 560 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| mti_ft_04 | 27 | `amorph.png` | 841x545 | 560 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| mti_ft_06 | 93 | `ledeburit_gefuege.png` | 860x604 | 430 | 1025 | 2.4 | verpixelt | Foto |
| mti_ft_06 | 91 | `perilitisches_gefuege.png` | 756x761 | 378 | 715 | 1.9 | verpixelt | Foto |
| mti_ft_06 | 20 | `Korngroesse.png` | 681x302 | 454 | 681 | 1.5 | leicht unscharf | **TikZ?** |
| mti_ft_06 | 46 | `binaeresSystem.png` | 927x454 | 927 | 1280 | 1.4 | leicht unscharf | **TikZ?** |
| mti_ft_06 | 37 | `Zustandsdiagramm.png` | 337x242 | 337 | 448 | 1.3 | leicht unscharf | **TikZ?** |
| mti_ft_06 | 37 | `Zustandsdiagramm_3.png` | 337x344 | 337 | 448 | 1.3 | leicht unscharf | **TikZ?** |
| mti_ft_06 | 57 | `Eutektikum.png` | 715x494 | 715 | 896 | 1.3 | leicht unscharf | **TikZ?** |
| mti_ft_06 | 31 | `Kornflaechenaetzung.png` | 356x139 | 356 | 384 | 1.1 | leicht unscharf | **TikZ?** |
| mti_ft_06 | 88 | `Zementit.png` | 967x917 | 483 | 512 | 1.1 | leicht unscharf | Foto |
| mti_ft_06 | 89 | `Zementit.png` | 967x917 | 483 | 512 | 1.1 | leicht unscharf | Foto |
| mti_ft_11 | 12 | `Testpyramide.png` | 1231x795 | 307 | 768 | 2.5 | verpixelt | Foto |
| mti_ft_11 | 10 | `KIC.png` | 607x405 | 404 | 768 | 1.9 | verpixelt | Foto |
| mti_ft_11 | 73 | `rt_schweissnaht_riss.png` | 755x262 | 377 | 480 | 1.3 | leicht unscharf | Foto |
| mti_ft_11 | 64 | `sandwichvarianten.png` | 1992x695 | 533 | 640 | 1.2 | leicht unscharf | prüfen |
| mti_ft_13 | 89 | `Bohrungen.png` | 458x545 | 229 | 605 | 2.6 | stark verpixelt | prüfen |
| mti_ft_13 | 88 | `abloesung_klebung.png` | 515x490 | 257 | 640 | 2.5 | verpixelt | Foto |
| mti_ft_13 | 2 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| mti_ft_13 | 94 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| mti_ft_13 | 79 | `formwerkzeug.png` | 544x362 | 362 | 640 | 1.8 | verpixelt | Foto |
| mti_ft_13 | 90 | `Poren.png` | 550x293 | 366 | 640 | 1.7 | verpixelt | Foto |
| mti_ft_13 | 67 | `faservergleich.png` | 1048x339 | 698 | 1048 | 1.5 | leicht unscharf | prüfen |
| mti_ft_13 | 80 | `gewebearten.png` | 463x522 | 463 | 576 | 1.2 | leicht unscharf | **TikZ?** |
| mti_ft_13 | 82 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| mti_ft_13 | 58 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| mti_ft_13 | 62 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| mti_ft_13 | 63 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| mti_ft_13 | 83 | `wickeln.png` | 784x508 | 522 | 576 | 1.1 | leicht unscharf | Foto |
| mti_ft_13 | 84 | `autoklav.png` | 575x672 | 575 | 576 | 1.0 | leicht unscharf | Foto |
| mti_ft_16 | 41 | `Bohrungen.png` | 458x545 | 229 | 605 | 2.6 | stark verpixelt | prüfen |
| mti_ft_16 | 40 | `abloesung_klebung.png` | 515x490 | 257 | 640 | 2.5 | verpixelt | Foto |
| mti_ft_16 | 30 | `formwerkzeug.png` | 544x362 | 362 | 640 | 1.8 | verpixelt | Foto |
| mti_ft_16 | 42 | `Poren.png` | 550x293 | 366 | 640 | 1.7 | verpixelt | Foto |
| mti_ft_16 | 43 | `Poren.png` | 550x293 | 366 | 640 | 1.7 | verpixelt | Foto |
| mti_ft_16 | 18 | `faservergleich.png` | 1048x339 | 698 | 1048 | 1.5 | leicht unscharf | prüfen |
| mti_ft_16 | 31 | `gewebearten.png` | 463x522 | 463 | 576 | 1.2 | leicht unscharf | **TikZ?** |
| mti_ft_16 | 32 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| mti_ft_16 | 33 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| mti_ft_16 | 10 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| mti_ft_16 | 14 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| mti_ft_16 | 15 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| mti_ft_16 | 34 | `wickeln.png` | 784x508 | 522 | 576 | 1.1 | leicht unscharf | Foto |
| mti_ft_16 | 35 | `autoklav.png` | 575x672 | 575 | 576 | 1.0 | leicht unscharf | Foto |

## Peridynamics

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| pd_01 | 6 | `Testpyramide.png` | 1231x795 | 307 | 640 | 2.1 | verpixelt | Foto |
| pd_01 | 5 | `cracksurfaces_PMMA.png` | 869x327 | 579 | 956 | 1.7 | verpixelt | Foto |
| pd_01 | 8 | `drehimpulserhaltung.png` | 692x923 | 461 | 576 | 1.2 | leicht unscharf | **TikZ?** |
| pd_01 | 5 | `crack.jpg` | 693x301 | 693 | 828 | 1.2 | leicht unscharf | Foto |
| pd_01 | 8 | `energieerhaltung.png` | 503x673 | 503 | 576 | 1.1 | leicht unscharf | **TikZ?** |

## Werkstofftechnik_1

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| wst_mb_01 | 49 | `Normalspannung.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| wst_mb_01 | 51 | `Schubspannung.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| wst_mb_01 | 52 | `Kompression.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| wst_mb_01 | 22 | `material_verbrauch.png` | 800x650 | 800 | 886 | 1.1 | leicht unscharf | **TikZ?** |
| wst_mb_03 | 61 | `Beispiel_plast.bmp` | 868x471 | 578 | 868 | 1.5 | leicht unscharf | **TikZ?** |
| wst_mb_03 | 18 | `Haltepunkte_knickpunkte.png` | 946x354 | 946 | 1280 | 1.4 | leicht unscharf | **TikZ?** |
| wst_mb_03 | 4 | `einheitszelle.png` | 395x393 | 395 | 512 | 1.3 | leicht unscharf | **TikZ?** |
| wst_mb_03 | 32 | `amorph.png` | 841x545 | 560 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst_mb_03 | 33 | `amorph.png` | 841x545 | 560 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst_mb_04 | 26 | `Korngroesse.png` | 681x302 | 454 | 681 | 1.5 | leicht unscharf | **TikZ?** |
| wst_mb_04 | 40 | `Kornflaechenaetzung.png` | 356x139 | 356 | 384 | 1.1 | leicht unscharf | **TikZ?** |
| wst_mb_04 | 1 | `mischkristalle.png` | 608x185 | 608 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst_mb_05 | 16 | `binaeresSystem.png` | 927x454 | 927 | 1280 | 1.4 | leicht unscharf | **TikZ?** |
| wst_mb_05 | 6 | `Zustandsdiagramm.png` | 337x242 | 337 | 448 | 1.3 | leicht unscharf | **TikZ?** |
| wst_mb_05 | 6 | `Zustandsdiagramm_3.png` | 337x344 | 337 | 448 | 1.3 | leicht unscharf | **TikZ?** |
| wst_mb_05 | 27 | `Eutektikum.png` | 715x494 | 715 | 896 | 1.3 | leicht unscharf | **TikZ?** |
| wst_mb_06 | 43 | `ledeburit_gefuege.png` | 860x604 | 430 | 1025 | 2.4 | verpixelt | Foto |
| wst_mb_06 | 44 | `ledeburit_gefuege.png` | 860x604 | 430 | 1025 | 2.4 | verpixelt | Foto |
| wst_mb_06 | 37 | `perilitisches_gefuege.png` | 756x761 | 378 | 715 | 1.9 | verpixelt | Foto |
| wst_mb_06 | 38 | `perilitisches_gefuege.png` | 756x761 | 378 | 715 | 1.9 | verpixelt | Foto |
| wst_mb_06 | 30 | `Zementit.png` | 967x917 | 483 | 512 | 1.1 | leicht unscharf | Foto |
| wst_mb_06 | 31 | `Zementit.png` | 967x917 | 483 | 512 | 1.1 | leicht unscharf | Foto |
| wst_mb_09 | 12 | `Testpyramide.png` | 1231x795 | 307 | 768 | 2.5 | verpixelt | Foto |
| wst_mb_09 | 10 | `KIC.png` | 607x405 | 404 | 768 | 1.9 | verpixelt | Foto |
| wst_mb_09 | 73 | `rt_schweissnaht_riss.png` | 755x262 | 377 | 480 | 1.3 | leicht unscharf | Foto |
| wst_mb_09 | 64 | `sandwichvarianten.png` | 1992x695 | 533 | 640 | 1.2 | leicht unscharf | prüfen |
| wst_mb_11 | 89 | `Bohrungen.png` | 458x545 | 229 | 605 | 2.6 | stark verpixelt | prüfen |
| wst_mb_11 | 88 | `abloesung_klebung.png` | 515x490 | 257 | 640 | 2.5 | verpixelt | Foto |
| wst_mb_11 | 2 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| wst_mb_11 | 94 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| wst_mb_11 | 79 | `formwerkzeug.png` | 544x362 | 362 | 640 | 1.8 | verpixelt | Foto |
| wst_mb_11 | 67 | `faservergleich.png` | 1048x339 | 698 | 1048 | 1.5 | leicht unscharf | prüfen |
| wst_mb_11 | 37 | `isolator.jpg` | 1536x1024 | 768 | 1080 | 1.4 | leicht unscharf | Foto |
| wst_mb_11 | 80 | `gewebearten.png` | 463x522 | 463 | 576 | 1.2 | leicht unscharf | **TikZ?** |
| wst_mb_11 | 82 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| wst_mb_11 | 58 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| wst_mb_11 | 62 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| wst_mb_11 | 63 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| wst_mb_11 | 83 | `wickeln.png` | 784x508 | 522 | 576 | 1.1 | leicht unscharf | Foto |
| wst_mb_11 | 84 | `autoklav.png` | 575x672 | 575 | 576 | 1.0 | leicht unscharf | Foto |
| wst_mb_12 | 33 | `Bohrungen.png` | 458x545 | 229 | 605 | 2.6 | stark verpixelt | prüfen |
| wst_mb_12 | 32 | `abloesung_klebung.png` | 515x490 | 257 | 640 | 2.5 | verpixelt | Foto |
| wst_mb_12 | 22 | `formwerkzeug.png` | 544x362 | 362 | 640 | 1.8 | verpixelt | Foto |
| wst_mb_12 | 34 | `Poren.png` | 550x293 | 366 | 640 | 1.7 | verpixelt | Foto |
| wst_mb_12 | 35 | `Poren.png` | 550x293 | 366 | 640 | 1.7 | verpixelt | Foto |
| wst_mb_12 | 1 | `FKV_struktur.png` | 1277x1265 | 425 | 726 | 1.7 | verpixelt | Foto |
| wst_mb_12 | 23 | `gewebearten.png` | 463x522 | 463 | 576 | 1.2 | leicht unscharf | **TikZ?** |
| wst_mb_12 | 24 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| wst_mb_12 | 25 | `manuell_ablage.png` | 475x542 | 475 | 576 | 1.2 | leicht unscharf | Foto |
| wst_mb_12 | 2 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| wst_mb_12 | 6 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| wst_mb_12 | 7 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| wst_mb_12 | 26 | `wickeln.png` | 784x508 | 522 | 576 | 1.1 | leicht unscharf | Foto |
| wst_mb_12 | 10 | `faservergleich.png` | 1048x339 | 698 | 711 | 1.0 | leicht unscharf | prüfen |
| wst_mb_12 | 27 | `autoklav.png` | 575x672 | 575 | 576 | 1.0 | leicht unscharf | Foto |

## Werkstofftechnik_2

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| wst2_mb_v01_bindungen | 51 | `dipol.png` | 556x316 | 556 | 640 | 1.2 | leicht unscharf | **TikZ?** |
| wst2_mb_v01_bindungen | 52 | `dipol.png` | 556x316 | 556 | 640 | 1.2 | leicht unscharf | **TikZ?** |
| wst2_mb_v02_festigkeit_plastizitaet | 12 | `teppich.png` | 743x417 | 743 | 768 | 1.0 | leicht unscharf | **TikZ?** |
| wst2_mb_v03_spannungen_dehnungen | 30 | `dehnraten.png` | 820x540 | 820 | 1024 | 1.2 | leicht unscharf | **TikZ?** |
| wst2_mb_v03_spannungen_dehnungen | 23 | `typ_ideal_elastisch.png` | 600x400 | 600 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst2_mb_v03_spannungen_dehnungen | 25 | `typ_ideal_elastoplastisch.png` | 600x400 | 600 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst2_mb_v03_spannungen_dehnungen | 27 | `typ_elastisch_verfestigung.png` | 600x400 | 600 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst2_mb_v09_doe | 4 | `zugpruefmaschine.png` | 442x299 | 221 | 640 | 2.9 | stark verpixelt | **TikZ?** |
| wst2_mb_v09_doe | 5 | `probe.png` | 1440x681 | 1440 | 1800 | 1.2 | leicht unscharf | **TikZ?** |
| wst2_mb_v10_ermuedung_rissbildung | 42 | `Bruchmoden.png` | 280x689 | 280 | 292 | 1.0 | leicht unscharf | **TikZ?** |
| wst2_mb_v10_ermuedung_rissbildung | 40 | `crack_concept.png` | 496x201 | 496 | 500 | 1.0 | leicht unscharf | **TikZ?** |
| wst2_mb_v11_faserverbund | 12 | `FKV_struktur.png` | 1277x1265 | 425 | 1140 | 2.7 | stark verpixelt | Foto |
| wst2_mb_v11_faserverbund | 13 | `FKV_struktur.png` | 1277x1265 | 425 | 1140 | 2.7 | stark verpixelt | Foto |
| wst2_mb_v11_faserverbund | 9 | `Masseverteilung.png` | 1170x637 | 780 | 1024 | 1.3 | leicht unscharf | **TikZ?** |
| wst2_mb_v11_faserverbund | 5 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| wst2_mb_v11_faserverbund | 59 | `phWert_einfluss.png` | 576x421 | 576 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst2_mb_v11_faserverbund | 92 | `chemikalienbestAramid.png` | 581x376 | 581 | 639 | 1.1 | leicht unscharf | **TikZ?** |
| wst2_mb_v11_faserverbund | 130 | `geparktes_auto.png` | 593x211 | 593 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst2_mb_v11_faserverbund | 57 | `temperatureinfluss.png` | 605x423 | 605 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| wst2_mb_v13_zfp | 22 | `Abb3.7s.png` | 353x184 | 235 | 498 | 2.1 | verpixelt | **TikZ?** |
| wst2_mb_v13_zfp | 49 | `Abb13.18d.png` | 755x256 | 377 | 648 | 1.7 | verpixelt | Foto |
| wst2_mb_v13_zfp | 49 | `Abb13.9d.png` | 755x262 | 377 | 633 | 1.7 | verpixelt | Foto |
| wst2_mb_v13_zfp | 23 | `Abb3.10s.png` | 319x511 | 212 | 319 | 1.5 | leicht unscharf | **TikZ?** |
| wst2_mb_v13_zfp | 24 | `Abb3.11s.png` | 564x363 | 376 | 564 | 1.5 | leicht unscharf | Foto |

## composites_01

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| composites_01 | 9 | `Masseverteilung.png` | 1170x637 | 780 | 1024 | 1.3 | leicht unscharf | **TikZ?** |
| composites_01 | 4 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |
| composites_01 | 12 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |
| composites_01 | 13 | `FKV_struktur.png` | 1277x1265 | 425 | 480 | 1.1 | leicht unscharf | Foto |

## composites_02

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| composites_02 | 43 | `hohlfasern.png` | 496x371 | 248 | 640 | 2.6 | stark verpixelt | prüfen |
| composites_02 | 98 | `fliesshilfe.png` | 569x215 | 569 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| composites_02 | 36 | `phWert_einfluss.png` | 576x421 | 576 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| composites_02 | 75 | `chemikalienbestAramid.png` | 581x376 | 581 | 639 | 1.1 | leicht unscharf | **TikZ?** |
| composites_02 | 34 | `temperatureinfluss.png` | 605x423 | 605 | 640 | 1.1 | leicht unscharf | **TikZ?** |

## fracture_and_fatigue_01

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| fracture_and_fatigue_01 | 1 | `FKV_struktur.png` | 1277x1265 | 425 | 726 | 1.7 | verpixelt | Foto |
| fracture_and_fatigue_01 | 2 | `FKV_Beispiele.png` | 1657x876 | 1066 | 1280 | 1.2 | leicht unscharf | **TikZ?** |

## gju_research

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| gju_research | 7 | `Testpyramide.png` | 1231x795 | 307 | 640 | 2.1 | verpixelt | Foto |
| gju_research | 6 | `cracksurfaces_PMMA.png` | 869x327 | 579 | 956 | 1.7 | verpixelt | Foto |
| gju_research | 9 | `drehimpulserhaltung.png` | 692x923 | 461 | 576 | 1.2 | leicht unscharf | **TikZ?** |
| gju_research | 6 | `crack.jpg` | 693x301 | 693 | 828 | 1.2 | leicht unscharf | Foto |
| gju_research | 9 | `energieerhaltung.png` | 503x673 | 503 | 576 | 1.1 | leicht unscharf | **TikZ?** |

## material_science_de_lecture_01

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| material_science_de_lecture_01 | 1 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| material_science_de_lecture_01 | 12 | `Normalspannung.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| material_science_de_lecture_01 | 13 | `Schubspannung.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| material_science_de_lecture_01 | 14 | `Kompression.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| material_science_de_lecture_01 | 37 | `Beispiel_plast.bmp` | 868x471 | 578 | 868 | 1.5 | leicht unscharf | **TikZ?** |
| material_science_de_lecture_01 | 22 | `Spannung-Dehnung.png` | 600x400 | 600 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| material_science_de_lecture_01 | 22 | `Spannung-Dehnrate.png` | 600x400 | 600 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| material_science_de_lecture_01 | 23 | `Spannung-Zeit.png` | 600x400 | 600 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| material_science_de_lecture_01 | 23 | `Hysteresis.png` | 600x400 | 600 | 640 | 1.1 | leicht unscharf | **TikZ?** |

## material_science_de_lecture_04

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| material_science_de_lecture_04 | 12 | `Testpyramide.png` | 1231x795 | 307 | 768 | 2.5 | verpixelt | Foto |
| material_science_de_lecture_04 | 9 | `KIC.png` | 607x405 | 404 | 768 | 1.9 | verpixelt | Foto |
| material_science_de_lecture_04 | 24 | `filter.png` | 1145x677 | 572 | 896 | 1.6 | verpixelt | Foto |
| material_science_de_lecture_04 | 11 | `FEM.png` | 593x312 | 593 | 768 | 1.3 | leicht unscharf | Foto |
| material_science_de_lecture_04 | 55 | `sandwichvarianten.png` | 1992x695 | 533 | 640 | 1.2 | leicht unscharf | prüfen |

## material_science_de_lecture_05

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| material_science_de_lecture_05 | 1 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| material_science_de_lecture_05 | 48 | `poisson.png` | 950x621 | 950 | 1101 | 1.2 | leicht unscharf | **TikZ?** |

## stream_material_science

| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |
|---|---|---|---|---|---|---|---|---|
| stream_wst_01 | 52 | `Normalspannung.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| stream_wst_01 | 54 | `Schubspannung.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| stream_wst_01 | 55 | `Kompression.gif` | 853x480 | 853 | 1279 | 1.5 | leicht unscharf | **TikZ?** |
| stream_wst_01 | 25 | `material_verbrauch.png` | 800x650 | 800 | 886 | 1.1 | leicht unscharf | **TikZ?** |
| stream_wst_03 | 59 | `Beispiel_plast.bmp` | 868x471 | 578 | 868 | 1.5 | leicht unscharf | **TikZ?** |
| stream_wst_03 | 18 | `Haltepunkte_knickpunkte.png` | 946x354 | 946 | 1280 | 1.4 | leicht unscharf | **TikZ?** |
| stream_wst_03 | 4 | `einheitszelle.png` | 395x393 | 395 | 512 | 1.3 | leicht unscharf | **TikZ?** |
| stream_wst_03 | 28 | `amorph.png` | 841x545 | 560 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| stream_wst_03 | 29 | `amorph.png` | 841x545 | 560 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| stream_wst_04 | 26 | `Korngroesse.png` | 681x302 | 454 | 681 | 1.5 | leicht unscharf | **TikZ?** |
| stream_wst_04 | 40 | `Kornflaechenaetzung.png` | 356x139 | 356 | 384 | 1.1 | leicht unscharf | **TikZ?** |
| stream_wst_04 | 2 | `mischkristalle.png` | 608x185 | 608 | 640 | 1.1 | leicht unscharf | **TikZ?** |
| stream_wst_05 | 16 | `binaeresSystem.png` | 927x454 | 927 | 1280 | 1.4 | leicht unscharf | **TikZ?** |
| stream_wst_05 | 6 | `Zustandsdiagramm.png` | 337x242 | 337 | 448 | 1.3 | leicht unscharf | **TikZ?** |
| stream_wst_05 | 6 | `Zustandsdiagramm_3.png` | 337x344 | 337 | 448 | 1.3 | leicht unscharf | **TikZ?** |
| stream_wst_05 | 27 | `Eutektikum.png` | 715x494 | 715 | 896 | 1.3 | leicht unscharf | **TikZ?** |
| stream_wst_06 | 41 | `ledeburit_gefuege.png` | 860x604 | 430 | 1025 | 2.4 | verpixelt | Foto |
| stream_wst_06 | 43 | `ledeburit_gefuege.png` | 860x604 | 430 | 1025 | 2.4 | verpixelt | Foto |
| stream_wst_06 | 36 | `perilitisches_gefuege.png` | 756x761 | 378 | 715 | 1.9 | verpixelt | Foto |
| stream_wst_06 | 37 | `perilitisches_gefuege.png` | 756x761 | 378 | 715 | 1.9 | verpixelt | Foto |
| stream_wst_06 | 29 | `Zementit.png` | 967x917 | 483 | 512 | 1.1 | leicht unscharf | Foto |
| stream_wst_06 | 30 | `Zementit.png` | 967x917 | 483 | 512 | 1.1 | leicht unscharf | Foto |
| stream_wst_06 | 31 | `Zementit.png` | 967x917 | 483 | 512 | 1.1 | leicht unscharf | Foto |
| stream_wst_09 | 12 | `Testpyramide.png` | 1231x795 | 307 | 768 | 2.5 | verpixelt | Foto |
| stream_wst_09 | 10 | `KIC.png` | 607x405 | 404 | 768 | 1.9 | verpixelt | Foto |
| stream_wst_09 | 73 | `rt_schweissnaht_riss.png` | 755x262 | 377 | 480 | 1.3 | leicht unscharf | Foto |
| stream_wst_09 | 64 | `sandwichvarianten.png` | 1992x695 | 533 | 640 | 1.2 | leicht unscharf | prüfen |
| stream_wst_11 | 2 | `crack.jpg` | 693x301 | 693 | 1657 | 2.4 | verpixelt | Foto |
| stream_wst_11 | 48 | `poisson.png` | 950x621 | 950 | 1101 | 1.2 | leicht unscharf | **TikZ?** |
| stream_wst_11 | 42 | `haerte_Keramik.png` | 826x643 | 826 | 924 | 1.1 | leicht unscharf | **TikZ?** |

## Nicht geprüft

| Foliensatz | Folie | Bild | Status |
|---|---|---|---|
| Berufsschule | 6 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| Berufsschule | 6 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| Berufsschule | 6 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| Berufsschule | 7 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| Berufsschule | 7 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| Berufsschule | 7 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| Berufsschule | 10 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| Berufsschule | 11 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| Berufsschule | 12 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| Berufsschule | 13 | `https://cdn1.vogel.de/unsafe/fit-in/1000x0/images.vogel.de/vogelonline/bdb/320000/320032/original.jpg` | extern (nicht geprüft) |
| Berufsschule | 18 | `https://leichtbau.dlr.de/wp-content/uploads/2023/06/Instrumentierung-1-1072x536.jpg` | extern (nicht geprüft) |
| Berufsschule | 25 | `https://leichtbau.dlr.de/wp-content/uploads/2021/06/DSC_5781-edit_web-500x281.jpg` | extern (nicht geprüft) |
| Berufungsvorlesung/biegelinie_2ordnung | 4 | `https://upload.wikimedia.org/wikipedia/commons/c/c8/GE_5.3-158_Beckum.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| Berufungsvorlesung/biegelinie_2ordnung | 5 | `https://upload.wikimedia.org/wikipedia/commons/6/63/Leafs1.jpg?utm_source=www.wikidata.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| Berufungsvorlesung/forschungsstrategie | 3 | `https://raw.githubusercontent.com/PeriHub/PeriLab.jl/main/assets/PeriLab_crack.gif` | extern (nicht geprüft) |
| Berufungsvorlesung/gesamtvortrag | 11 | `https://upload.wikimedia.org/wikipedia/commons/c/c8/GE_5.3-158_Beckum.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| Berufungsvorlesung/gesamtvortrag | 12 | `https://upload.wikimedia.org/wikipedia/commons/6/63/Leafs1.jpg?utm_source=www.wikidata.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| Berufungsvorlesung/gesamtvortrag | 30 | `https://raw.githubusercontent.com/PeriHub/PeriLab.jl/main/assets/PeriLab_crack.gif` | extern (nicht geprüft) |
| Engineering_Mechanics/e_05 | 2 | `https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Forth_Bridge_20140319.jpg/1280px-Forth_Bridge_20140319.jpg` | extern (nicht geprüft) |
| Engineering_Mechanics/e_05 | 2 | `https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/Solingen_--_M%C3%BCngstener_Br%C3%BCcke_%2810403938084%29.jpg/1280px-Solingen_--_M%C3%BCngstener_Br%C3%BCcke_%2810403938084%29.jpg` | extern (nicht geprüft) |
| Engineering_Mechanics/e_05 | 3 | `https://upload.wikimedia.org/wikipedia/commons/thumb/b/b8/Liebherr_tower_crane_at_reconstruction_of_the_GES-2_in_Moscow.jpg/1280px-Liebherr_tower_crane_at_reconstruction_of_the_GES-2_in_Moscow.jpg` | extern (nicht geprüft) |
| Engineering_Mechanics/e_05 | 3 | `https://upload.wikimedia.org/wikipedia/commons/thumb/1/16/Electricity_Pylon_-_Norris_Dam%2C_Rocky_Top%2C_Tennessee_-_March_8%2C_2015.jpg/1280px-Electricity_Pylon_-_Norris_Dam%2C_Rocky_Top%2C_Tennessee_-_March_8%2C_2015.jpg` | extern (nicht geprüft) |
| Engineering_Mechanics/e_05 | 3 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/a8/Tour_Eiffel_Wikimedia_Commons.jpg/1280px-Tour_Eiffel_Wikimedia_Commons.jpg` | extern (nicht geprüft) |
| Faserverbund_02 | 7 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-662-65613-6_7/MediaObjects/531511_1_De_7_Fig2_HTML.png?as=webp` | extern (nicht geprüft) |
| Faserverbund_02 | 8 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-662-65613-6_7/MediaObjects/531511_1_De_7_Fig3_HTML.png?as=webp` | extern (nicht geprüft) |
| Faserverbund_02 | 10 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-662-65613-6_7/MediaObjects/531511_1_De_7_Fig1_HTML.png?as=webp` | extern (nicht geprüft) |
| Faserverbundwerkstoffe/composites_v02_fasern | 16 | `http://www.payer.de/manu/manu02025.jpg` | extern (nicht geprüft) |
| Faserverbundwerkstoffe/composites_v02_fasern | 16 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Aramid_fiber2.jpg` | extern (nicht geprüft) |
| Faserverbundwerkstoffe/composites_v02_fasern | 17 | `https://upload.wikimedia.org/wikipedia/commons/e/e2/Glasfaser_Roving.jpg` | extern (nicht geprüft) |
| Faserverbundwerkstoffe/composites_v02_fasern | 17 | `https://upload.wikimedia.org/wikipedia/commons/2/21/Baustahlkorrosion.jpg` | extern (nicht geprüft) |
| Faserverbundwerkstoffe/composites_v02_fasern | 28 | `https://industrieanzeiger.industrie.de/wp-content/uploads/M/u/Mubea02_C1FB8B31-6B49-4D1B-B3EA-530A93A41159.jpg` | extern (nicht geprüft) |
| Faserverbundwerkstoffe/composites_v02_fasern | 58 | `https://leichtbau.dlr.de/wp-content/uploads/2019/10/Garbade_Illu_IB19-1-2000x1158.jpg` | extern (nicht geprüft) |
| Faserverbundwerkstoffe/composites_v04_halbzeuge | 37 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| Faserverbundwerkstoffe/composites_v10_auslegung | 15 | `https://upload.wikimedia.org/wikipedia/commons/f/f5/Spannung_5.svg` | extern (nicht geprüft) |
| Faserverbundwerkstoffe | 8 | `./assets/energieverbrauch.png` | fehlt |
| Faserverbundwerkstoffe | 18 | `./assets/UD-verbund.png` | fehlt |
| Faserverbundwerkstoffe | 28 | `./assets/faservolumenanteil.png` | fehlt |
| Faserverbundwerkstoffe | 32 | `./assets/rovingdicke.png` | fehlt |
| FractureFatigue/FF_HCF | 3 | `https://upload.wikimedia.org/wikipedia/commons/1/1c/Woehlerlinie.png` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 7 | `https://www.tec-science.com/wp-content/uploads/2021/03/en-fatigue-test-setup.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 7 | `https://www.tec-science.com/wp-content/uploads/2021/03/en-fatigue-testanimation-rotating-bending-test.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 11 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-erstellung.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 13 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-spannungsverhaeltnis.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 14 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-spannungsverhaeltnis.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 15 | `https://www.ing-hanke.de/wp-content/uploads/2020/03/Dauerfestigkeitsschaulbild_Smith-Diagramm.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 16 | `https://www.ing-hanke.de/wp-content/uploads/2020/03/Dauerfestigkeitsschaulbild_Smith-Diagramm.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 25 | `https://upload.wikimedia.org/wikipedia/commons/3/3a/Rainflow_counting_vs_stress-strain_curve.svg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 26 | `https://upload.wikimedia.org/wikipedia/commons/f/f8/Rainflow_analysis_for_tensile_peaks.svg` | extern (nicht geprüft) |
| FractureFatigue/FF_HCF | 32 | `https://www.mathworks.com/help/examples/signal/win64/PracticalIntroToFatigueAnalysisUsingRainflowCountingExample_06.png` | extern (nicht geprüft) |
| FractureFatigue/FF_PD | 2 | `https://m.blog.hu/az/azenrakom/image/imported/2017-09-26/14637984/35484062_broken_tempered_glass_closeup_background_of_glass_was_smashed_stock_photo.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_PD | 7 | `../assets/Figures/impulserhaltung.png` | fehlt |
| FractureFatigue/FF_PD | 7 | `../assets/Figures/drehimpulserhaltung.png` | fehlt |
| FractureFatigue/FF_PD | 7 | `../assets/Figures/energieerhaltung.png` | fehlt |
| FractureFatigue/FF_PD | 13 | `../assets/Figures/PeriMesh.PNG` | fehlt |
| FractureFatigue/FF_PD | 21 | `https://raw.githubusercontent.com/PeriHub/PeriLab.jl/main/assets/PeriLab_crack.gif` | extern (nicht geprüft) |
| FractureFatigue/FF_bonds | 4 | `../assets/Figures/wst/Atommodelle.png` | fehlt |
| FractureFatigue/FF_bonds | 9 | `https://upload.wikimedia.org/wikipedia/commons/0/00/Periodensystem_Einfach.svg` | extern (nicht geprüft) |
| FractureFatigue/FF_bonds | 11 | `../assets/Figures/bindungen.png` | fehlt |
| FractureFatigue/FF_bonds | 13 | `../assets/Figures/bindungen.png` | fehlt |
| FractureFatigue/FF_bonds | 14 | `https://upload.wikimedia.org/wikipedia/commons/5/51/12-6-Lennard-Jones-Potential.svg` | extern (nicht geprüft) |
| FractureFatigue/FF_bonds | 16 | `../assets/Figures/wst/federmodell.png` | fehlt |
| FractureFatigue/FF_bonds | 24 | `https://upload.wikimedia.org/wikipedia/commons/5/51/12-6-Lennard-Jones-Potential.svg` | extern (nicht geprüft) |
| FractureFatigue/FF_bonds | 54 | `https://upload.wikimedia.org/wikipedia/commons/e/e4/Material-comparison--strength-vs-density_plain.svg` | extern (nicht geprüft) |
| FractureFatigue/FF_introduction | 3 | `https://i.imgur.com/3fbH1Vm.jpeg` | extern (nicht geprüft) |
| FractureFatigue/FF_introduction | 4 | `https://upload.wikimedia.org/wikipedia/commons/1/1e/Aloha_Airlines_Flight_243_fuselage.png` | extern (nicht geprüft) |
| FractureFatigue/FF_introduction | 5 | `https://i.redd.it/ad8daopd59e61.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_introduction | 15 | `https://upload.wikimedia.org/wikipedia/commons/6/6f/Crack_propagation_curve_Paris%27_law.svg` | extern (nicht geprüft) |
| FractureFatigue/FF_micromechanics_seminar | 10 | `./assets/Abb8.33.png` | fehlt |
| FractureFatigue/FF_micromechanics_seminar | 14 | `./assets/Abb8.34.png` | fehlt |
| FractureFatigue/FF_micromechanics_seminar | 19 | `./assets/Abb8.35.png` | fehlt |
| FractureFatigue/FF_micromechanics_seminar | 23 | `./assets/Abb8.36.png` | fehlt |
| FractureFatigue/FF_numerics_PD | 3 | `https://m.blog.hu/az/azenrakom/image/imported/2017-09-26/14637984/35484062_broken_tempered_glass_closeup_background_of_glass_was_smashed_stock_photo.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_numerics_PD | 6 | `../assets/Figures/impulserhaltung.png` | fehlt |
| FractureFatigue/FF_numerics_PD | 6 | `../assets/Figures/drehimpulserhaltung.png` | fehlt |
| FractureFatigue/FF_numerics_PD | 6 | `../assets/Figures/energieerhaltung.png` | fehlt |
| FractureFatigue/FF_numerics_PD | 15 | `../assets/Figures/PeriMesh.PNG` | fehlt |
| FractureFatigue/FF_numerics_PD | 27 | `https://raw.githubusercontent.com/PeriHub/PeriLab.jl/main/assets/PeriLab_crack.gif` | extern (nicht geprüft) |
| FractureFatigue/FF_parameter | 11 | `https://upload.wikimedia.org/wikipedia/commons/c/c7/Mohr_Circle.svg` | extern (nicht geprüft) |
| FractureFatigue/FF_parameter | 21 | `https://wiki.polymerservice-merseburg.de/images/thumb/d/df/Rissoeffnungsmoden.jpg/600px-Rissoeffnungsmoden.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_types_of_fatigue | 17 | `https://materialmagazin.com/images/bilder/labor/Brucharten-450px_0.png` | extern (nicht geprüft) |
| FractureFatigue/FF_types_of_fatigue | 38 | `https://fatigue-life.com/wp-content/uploads/2019/11/rotor_disc-600x760.jpg` | extern (nicht geprüft) |
| FractureFatigue/FF_types_of_fatigue | 46 | `https://upload.wikimedia.org/wikipedia/commons/6/6f/Crack_propagation_curve_Paris%27_law.svg` | extern (nicht geprüft) |
| GJU_mat_introduction | 3 | `https://assets.weforum.org/editor/O0kfISVKT3B1KgiiJecM2jpNSGbWr4ZEFo8s4huwCFs.png` | extern (nicht geprüft) |
| GJU_mat_introduction | 4 | `https://www.eit.edu.au/wp-content/uploads/2023/05/Circular_Economy_Adobe_488598331_Resized-2.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 6 | `https://tse1.mm.bing.net/th/id/OIP.qha1-4OXRbcA46hpvHf1AwHaCx?cb=12&pid=Api` | extern (nicht geprüft) |
| GJU_mat_introduction | 7 | `https://leichtbau.dlr.de/wp-content/uploads/2022/11/Abbildung-1_Innovationsbericht_Wasserstofftank_CG06_mlo_korr.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 8 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/High_Speed_Railroad_Map_of_Europe.svg` | extern (nicht geprüft) |
| GJU_mat_introduction | 9 | `https://www.dke.de/image/1902644/stage_md/1023/512/5/airborne-wind-energy-offshore.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 18 | `https://www.mapsofindia.com/world-map/germany/germany-states-and-capital-map.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 20 | `https://cleanenergycanada.org/wp-content/uploads/2022/03/EV-Affordability-SocialPostcards-3-scaled.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 21 | `https://c8.alamy.com/comp/2WEWWK0/salzgitter-ag-steelworks-salzgitter-ag-avacon-and-lime-tree-launch-the-operation-of-industrial-hydrogen-production-based-on-electricity-from-wind-2WEWWK0.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 43 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 43 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 43 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 44 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 44 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 44 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 47 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 48 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| GJU_mat_introduction | 49 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| GJU_mat_introduction | 55 | `https://cdn1.vogel.de/unsafe/fit-in/1000x0/images.vogel.de/vogelonline/bdb/320000/320032/original.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 61 | `https://leichtbau.dlr.de/wp-content/uploads/2023/06/Instrumentierung-1-1072x536.jpg` | extern (nicht geprüft) |
| GJU_mat_introduction | 73 | `https://leichtbau.dlr.de/wp-content/uploads/2021/06/DSC_5781-edit_web-500x281.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 6 | `https://assets.weforum.org/editor/O0kfISVKT3B1KgiiJecM2jpNSGbWr4ZEFo8s4huwCFs.png` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 17 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Gu%C3%9Fteil_2007.gif` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 17 | `https://upload.wikimedia.org/wikipedia/commons/2/2e/LPD_22_MAR_2010.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 18 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 19 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 19 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 19 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 20 | `https://upload.wikimedia.org/wikipedia/commons/c/ca/Langstab-Isolator_110_kV.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 21 | `https://upload.wikimedia.org/wikipedia/commons/1/15/Magnifying_Glass_Photo.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 22 | `https://leichtbau.dlr.de/wp-content/uploads/2022/03/boom_blank_be.png` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 41 | `https://upload.wikimedia.org/wikipedia/commons/6/65/Querkontraktion_am_einachsig_gezogenen_Stab.png` | extern (nicht geprüft) |
| MTI/mti_ft_01 | 47 | `https://upload.wikimedia.org/wikipedia/commons/f/f3/Silly_putty_dripping.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 1 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 3 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 5 | `https://upload.wikimedia.org/wikipedia/commons/0/00/Periodensystem_Einfach.svg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 9 | `https://wisc.pb.unizin.org/app/uploads/sites/564/2020/06/Unit01Day06-H2MoleculeEvsBondLengthFinal.png` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 15 | `https://upload.wikimedia.org/wikipedia/commons/c/c5/NaCl-Obtenci%C3%B3n-2.svg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 18 | `https://upload.wikimedia.org/wikipedia/commons/d/d7/Calcium-fluoride-3D-ionic.png` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 39 | `https://upload.wikimedia.org/wikipedia/commons/4/41/Nuvola_di_elettroni.svg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 56 | `https://upload.wikimedia.org/wikipedia/commons/c/cf/Forze_di_London.png` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 63 | `https://upload.wikimedia.org/wikipedia/commons/1/1a/Acetic_Acid_Hydrogenbridge_V.2.svg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 68 | `https://upload.wikimedia.org/wikipedia/commons/1/19/Lego_bricks.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 69 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Bundesarchiv_Bild_183-P0619-306%2C_Trabant_601.jpg/640px-Bundesarchiv_Bild_183-P0619-306%2C_Trabant_601.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 70 | `https://upload.wikimedia.org/wikipedia/commons/5/5b/Graphene-graphite_relation.svg` | extern (nicht geprüft) |
| MTI/mti_ft_02 | 71 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Circular_HEPA_air_filter_%26_activated_carbon_filter_%281%29.jpg/640px-Circular_HEPA_air_filter_%26_activated_carbon_filter_%281%29.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 5 | `https://upload.wikimedia.org/wikipedia/commons/1/1d/SchmelzofenArbeiter.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 9 | `https://upload.wikimedia.org/wikipedia/commons/5/5f/Black-band_ironstone_%28aka%29.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 10 | `https://upload.wikimedia.org/wikipedia/commons/b/b0/Casting.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 13 | `https://upload.wikimedia.org/wikipedia/commons/1/1d/SchmelzofenArbeiter.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 14 | `https://upload.wikimedia.org/wikipedia/commons/2/2b/Haandform-e.png` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 15 | `https://smp-prototypen.de/wp-content/uploads/2022/09/DSC_9916-scaled.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 17 | `https://upload.wikimedia.org/wikipedia/commons/6/63/Low_pressure_permanent_mold_casting_schematic-de.svg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 21 | `https://upload.wikimedia.org/wikipedia/commons/e/e0/Druckgie%C3%9Fmaschine.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 23 | `https://upload.wikimedia.org/wikipedia/commons/9/9d/Continuous_casting_%28Tundish_and_Mold%29-2_NT.PNG` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 26 | `https://upload.wikimedia.org/wikipedia/commons/7/71/Lutetium_1cm3_cube.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 27 | `https://upload.wikimedia.org/wikipedia/commons/7/71/Lutetium_1cm3_cube.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 30 | `https://www.inggo.com/fileadmin/_migrated/pics/1t_2_2_2_4_i01.gif` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 35 | `https://wiki.arnold-horsch.de/images/6/6e/EKD-1.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 37 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-eisen-kohlenstoff-diagramm-anteile-vollstaendig.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 41 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-druckversuch-druckspannung-stauchungs-diagramm.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 43 | `https://www.giessereilexikon.com/uploads/tx_d3ency/189-01.png` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 44 | `https://www.giessereilexikon.com/uploads/tx_d3ency/189-01.png` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 46 | `https://upload.wikimedia.org/wikipedia/commons/b/b0/Bremsanlage.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| MTI/mti_ft_03 | 47 | `https://matdania.com/wp-content/uploads/2017/04/Nodular_Iron.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 11 | `https://upload.wikimedia.org/wikipedia/commons/d/d5/Miller_Indices_Felix_Kling.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 13 | `https://www.edelmetallschmiede.ch/wp-content/uploads/2018/05/Gefuege1.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 19 | `https://upload.wikimedia.org/wikipedia/commons/f/fe/Spruce_plywood.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 19 | `https://upload.wikimedia.org/wikipedia/commons/0/03/14-05-28-LEGO-by-RalfR-061.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 24 | `https://cdn1.slideserve.com/3117708/slide1-l.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 29 | `https://upload.wikimedia.org/wikipedia/commons/4/4b/Silica.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 35 | `https://upload.wikimedia.org/wikipedia/commons/2/22/Schema_-_n-dotiertes_Silicium.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 35 | `https://upload.wikimedia.org/wikipedia/commons/0/0d/Schema_-_p-dotiertes_Silicium.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 37 | `https://upload.wikimedia.org/wikipedia/commons/7/77/Versetzung_im_2D-Kristall.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 38 | `https://upload.wikimedia.org/wikipedia/commons/9/99/Dislocation_edge_d2.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 38 | `https://upload.wikimedia.org/wikipedia/commons/5/52/Dislocation_screw_e.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 44 | `https://www.struers.com/-/media/Struers-media-library/Knowledge/Materials/Grain-structures/FIg-0A-974x732-px.jpg?lm=20191009T054854Z&h=732&w=974&hash=4504C0AA9A9B6DEB6BDF91CC93EDF46ED9AADF75` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 58 | `https://upload.wikimedia.org/wikipedia/commons/6/64/Spgs-Dehnungs-Kurve_Dehngrenze.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 60 | `https://upload.wikimedia.org/wikipedia/commons/6/6e/Spgs-Dehnungs-Kurve_Streckgrenze.svg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 62 | `https://leichtbau.dlr.de/wp-content/uploads/2022/03/boom_blank_be.png` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 63 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 64 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_04 | 65 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 1 | `https://bortec-group.com/app/uploads/resized/2022/07/kaltumformung-1-2560x0-c-center.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 6 | `https://bortec-group.com/app/uploads/resized/2022/07/kaltumformung-1-2560x0-c-center.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 10 | `https://www.iph-hannover.de/_thumbnails_/1261_2_Umformtechnik_Pleuel1_IPH_Ralf_Buechler.jpg?m=1593587632` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 10 | `https://www.durr.com/fileadmin/_processed_/1/2/csm_duerr-hot-working_2db6833f4b.webp` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 13 | `https://upload.wikimedia.org/wikipedia/commons/e/ef/Extruded_aluminium_section_x3.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 21 | `https://qform3d.de/files_de/images/Schema%20des%20Flachwalzens_0.png` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 22 | `https://qform3d.de/files_de/images/Profilwalzen_qform_0.png` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 23 | `https://qform3d.de/files_de/images/Schema%20des%20Querkeilwalzens_0.png` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 24 | `https://qform3d.de/files_de/images/Schema%20des%20Schraegwalzlochprozesses.png` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 24 | `https://qform3d.de/files_de/images/Schema%20des%20Schraegwalzprozesses.png` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 25 | `https://upload.wikimedia.org/wikipedia/commons/9/90/Filage_direct_de.png` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 25 | `https://upload.wikimedia.org/wikipedia/commons/5/5c/Strangkkp.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 26 | `https://upload.wikimedia.org/wikipedia/commons/f/f4/Biegeanimation_2D.gif` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 27 | `https://upload.wikimedia.org/wikipedia/commons/3/3f/Swing-folding-ani.gif` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 28 | `https://upload.wikimedia.org/wikipedia/commons/c/cc/Rundwalzen.png` | extern (nicht geprüft) |
| MTI/mti_ft_05 | 29 | `https://upload.wikimedia.org/wikipedia/commons/f/fc/Emboutissage1.png` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 1 | `https://wiki.arnold-horsch.de/images/6/6e/EKD-1.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 6 | `https://upload.wikimedia.org/wikipedia/commons/a/a8/114_once_an_iceberg_now_a_Growler_and_a_scupture_V-P_%28cropped%29.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 6 | `https://upload.wikimedia.org/wikipedia/commons/4/4e/Nuclear_Power_Plant_Cattenom.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 15 | `https://upload.wikimedia.org/wikipedia/commons/a/a7/Vanadium-bar.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 15 | `https://upload.wikimedia.org/wikipedia/commons/5/5e/AlubronzeCuAl20v500.png` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 16 | `https://upload.wikimedia.org/wikipedia/commons/a/a7/Gefuegebildung.png` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 27 | `https://tse1.mm.bing.net/th/id/OIP.tK_WZq_J28dNU-D5WwcJhwHaC8?pid=Api` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 33 | `https://wiki.arnold-horsch.de/images/a/a5/16MnCrS5-CRIDA_Gr%C3%BCn.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 39 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 68 | `https://upload.wikimedia.org/wikipedia/commons/b/b9/Peritektikum.svg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 71 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 82 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-eisen-kohlenstoff-diagramm-anteile-vollstaendig.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 83 | `https://upload.wikimedia.org/wikipedia/commons/b/be/Ductility.svg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 96 | `https://upload.wikimedia.org/wikipedia/commons/f/fa/Steel_035_water_quenched.png` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 97 | `https://upload.wikimedia.org/wikipedia/commons/0/00/522OB80Si10_450.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 98 | `https://upload.wikimedia.org/wikipedia/commons/0/00/522OB80Si10_450.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 102 | `https://upload.wikimedia.org/wikipedia/commons/f/f2/Heat-Treating-Furnace.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 125 | `http://wiki.arnold-horsch.de/images/3/36/Flamm-1.png` | extern (nicht geprüft) |
| MTI/mti_ft_06 | 125 | `http://wiki.arnold-horsch.de/images/c/c8/Induktion-1.png` | extern (nicht geprüft) |
| MTI/mti_ft_07 | 1 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/a8/Ductile_cast_iron_pipes.JPG/1280px-Ductile_cast_iron_pipes.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_07 | 37 | `https://upload.wikimedia.org/wikipedia/commons/f/fd/Cast_iron_tensile_test.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_07 | 39 | `https://upload.wikimedia.org/wikipedia/commons/7/7a/GGV-GGG.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_07 | 40 | `https://upload.wikimedia.org/wikipedia/commons/thumb/b/b8/Gusseisen_mit_Lamellengraphit.jpg/1280px-Gusseisen_mit_Lamellengraphit.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_07 | 41 | `https://upload.wikimedia.org/wikipedia/commons/3/32/GJS-400-15_.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 1 | `https://upload.wikimedia.org/wikipedia/commons/9/90/SchlichtenDrehen.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 9 | `https://upload.wikimedia.org/wikipedia/commons/1/1e/L%C3%A4ngs-Rund-Drehen.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 9 | `https://upload.wikimedia.org/wikipedia/commons/4/43/Fraisage_surfacage.svg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 9 | `https://upload.wikimedia.org/wikipedia/commons/c/cc/Unbestimmte_Schneide.svg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 11 | `https://upload.wikimedia.org/wikipedia/commons/d/db/Spanbildung.png` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 11 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-642-19772-7_2/MediaObjects/978-3-642-19772-7_2_Fig3_HTML.jpg?as=webp` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 12 | `https://d2wg98g6yh9seo.cloudfront.net/users/274851/274851_NicudaRomaFeziRi5386415885862914.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 13 | `https://upload.wikimedia.org/wikipedia/commons/1/1e/L%C3%A4ngs-Rund-Drehen.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 24 | `https://upload.wikimedia.org/wikipedia/commons/1/1e/L%C3%A4ngs-Rund-Drehen.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 28 | `https://upload.wikimedia.org/wikipedia/commons/4/43/Fraisage_surfacage.svg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 29 | `http://www.matthiashertel.de/Technologien/Bohren/Bohren.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 32 | `http://www.fachlexika.de/technik/mechatronik/schleifverfahren.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_08 | 41 | `https://upload.wikimedia.org/wikipedia/commons/c/cc/Laserschema.svg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 1 | `https://www.home-of-welding.com/storage/media/images/6246/conversions/bild6-full.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 8 | `http://www.iew.eu/wp-content/uploads/2017/03/Schrumpfen_05.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 9 | `https://examio-mediafiles1.s3.eu-west-1.amazonaws.com/abb36-schraubenverbindungen-print.png` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 13 | `https://cdn.shopify.com/s/files/1/0570/8706/6261/files/ladungssicherung-formschluessig.jpg?v=1703969772` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 13 | `https://i0.wp.com/gisstec.de/wp-content/uploads/2017/08/Nutenstossen-Passfedernut-Keilwelle.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 15 | `https://cdn.schuetz-licht.com/image/Wissen/Schweissnahtpruefung/A-Mass/Schweissnaht-Analyse.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 20 | `https://upload.wikimedia.org/wikipedia/commons/e/e3/Oxyfuel_gas_welding_operation-de.svg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 23 | `https://upload.wikimedia.org/wikipedia/commons/5/5d/Spot_welding_1anim.gif` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 31 | `https://upload.wikimedia.org/wikipedia/commons/2/24/Schwei%C3%9Fbarkeit.png` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 41 | `https://media.springernature.com/original/springer-static/image/chp%3A10.1007%2F978-3-642-39501-7_8/MediaObjects/9393_9_De_8_Fig9_HTML.gif` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 45 | `https://tse1.mm.bing.net/th?id=OIP.5afDTb3Ps_6IZ4dBOnbBbAHaE8&pid=Api` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 51 | `https://heise.cloudimg.io/v7/_www-heise-de_/imgs/18/3/2/3/1/5/4/7/zersa_gte_rotorbla_tter_wea_recycling_c.jpg-c83f0d5959c06ce3.jpeg?org_if_sml=1&q=75&width=1600` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 51 | `https://sika.scene7.com/is/image/sika/glo-robot-adhesive-application-metal-profile?wid=1280&crop=0%2C1843%2C3735%2C3637` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 55 | `https://upload.wikimedia.org/wikipedia/commons/a/a7/Wichtige%2C_bei_der_Klebstoffauswahl_zu_ber%C3%BCcksichtigende_Kriterien.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 61 | `https://upload.wikimedia.org/wikipedia/commons/1/1a/Verlappen.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 62 | `https://upload.wikimedia.org/wikipedia/commons/a/ae/Durchsetzf%C3%BCgen_zweier_Bleche_als_2D-Animation_und_Stufensetzfolge.gif` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 63 | `https://upload.wikimedia.org/wikipedia/commons/f/f4/Rivet.svg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 63 | `https://upload.wikimedia.org/wikipedia/commons/d/d8/Popnagel.gif` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 64 | `https://p0.pikist.com/photos/541/785/industry-technology-airplane-transportation-system-vehicle-rivets.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_09 | 64 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Nieten_Hohenzollernbr%C3%BCcke_K%C3%B6ln_03.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 1 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Smith2.svg` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 3 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Sleeping_students.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 5 | `https://upload.wikimedia.org/wikipedia/commons/9/96/Pedalarm_Bruch.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 6 | `https://upload.wikimedia.org/wikipedia/commons/b/b2/Fatigue_Test_on_Fuselage_of_Comet_1_G-ALYU_%2827698073420%29.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 7 | `https://upload.wikimedia.org/wikipedia/commons/1/1e/Aloha_Airlines_Flight_243_fuselage.png` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 18 | `https://upload.wikimedia.org/wikipedia/commons/1/1c/Woehlerlinie.png` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 25 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-erstellung.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 26 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Smith2.svg` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 46 | `https://upload.wikimedia.org/wikipedia/commons/3/31/Rt%2BRv%2BRp.gif` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 47 | `https://encyclopedia.pub/media/item_content/202209/6333de2d03ef5energies-15-05672-g008.png` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 50 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig1_HTML.gif?as=webp` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 50 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig10_HTML.gif?as=webp` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 52 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Cavitation.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_10 | 53 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 1 | `https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 7 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Ratte-Vache.jpeg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 8 | `https://upload.wikimedia.org/wikipedia/commons/c/cb/Paramecium.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 9 | `https://espirituracer.com/archivos/2018/06/crash-test-volvo-855x463.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 16 | `https://upload.wikimedia.org/wikipedia/commons/0/0c/Inspekt_desk_50kN_IMGP8563.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 16 | `https://upload.wikimedia.org/wikipedia/commons/6/6f/Al_tensile_test.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 18 | `https://www.zwickroell.com/fileadmin/_processed_/2/7/csm_ASTME8_Probenkoerper_mit_Massen_a69594facc.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 18 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Cruciform.png` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 18 | `https://upload.wikimedia.org/wikipedia/commons/3/30/Pruefstaebchen.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 22 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/28/Deroulement_rupture_ductile.svg/1920px-Deroulement_rupture_ductile.svg.png` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 38 | `https://wiki.polymerservice-merseburg.de/images/thumb/d/df/Rissoeffnungsmoden.jpg/600px-Rissoeffnungsmoden.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 63 | `https://sentin.ai/wp-content/uploads/2020/08/POD-Curve-768x768.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 64 | `https://upload.wikimedia.org/wikipedia/commons/4/44/Kohlenstofffasermatte.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 68 | `https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Ressuage_principe_2.svg/330px-Ressuage_principe_2.svg.png` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 72 | `https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig1/AS:297342013067264@1447903268377/Plate-and-actuator_W640.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 72 | `https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig3/AS:297342013067266@1447903268956/The-continues-debonding-region-A-shown-by-C-T-images-in-several-frames-see-Fig-2_W640.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 77 | `https://www.researchgate.net/profile/Andrzej-Rysak/publication/291827506/figure/fig4/AS:322054793515011@1453795254691/Modal-analysis-of-the-vibrating-beam-in-the-fixed-mass-case-The-corresponding-bending_W640.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 77 | `https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Modal_testing-detail.tif/lossy-page1-489px-Modal_testing-detail.tif.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 79 | `https://upload.wikimedia.org/wikipedia/commons/0/07/Overview_Seismic_Waves.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 81 | `https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 82 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Wave_group.gif` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 89 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/UT_principe.svg/660px-UT_principe.svg.png` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 90 | `https://upload.wikimedia.org/wikipedia/commons/0/08/Swing_shaft_spline_cracking.png` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 92 | `https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-2-DE.png` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 93 | `https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-1-DE.png` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 95 | `https://wiki.polymerservice-merseburg.de/images/4/40/A_bild.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 96 | `https://www.spektrum.de/lexika/images/physik/fff925_w.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 97 | `https://upload.wikimedia.org/wikipedia/de/1/1f/C-bild-2.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 98 | `https://wiki.polymerservice-merseburg.de/images/a/a7/D_Bild_Technik-4.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 98 | `https://wiki.polymerservice-merseburg.de/images/a/af/D_Bild_Technik-1.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 99 | `https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 107 | `https://www.geosig.com/images/page_image_111.png` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig5.jpeg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig4.jpeg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig2.jpeg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 110 | `https://onlinelibrary.wiley.com/cms/asset/7f3901c5-5735-4b5f-8ce1-655b4e3fcfe7/mfig001.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 112 | `https://www.researchgate.net/profile/Joseph-Morlier/publication/233854676/figure/fig3/AS:339754907389955@1458015290184/Modal-Assurance-Criteria-MAC-of-modeshapes-of-undamaged-plate-Vs-damaged-plate-gives-no_W640.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 113 | `https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 117 | `https://www.ikts.fraunhofer.de/de/abteilungen/werkstoff_prozesscharakterisierung/korrelative_mikroskopie_und_materialdaten/fa_multiskalige-3D-analytik_datenkorrelation_und_praeparation_in_der_halbleiterentwicklung/jcr:content/contentPar/sectioncomponent_cop/sectionParsys/imagerow/imageComponent1/image.img.4col.jpg/1683533051397/39-4-3d-detailansicht-eines-cpu-chips.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 118 | `https://static1.olympus-ims.com/data/Image/appnotes/GrainSizeAnalysis_AppNote_img4_rev.jpg?rev=9463` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 119 | `https://upload.wikimedia.org/wikipedia/commons/e/ef/Funktionsprinzip_REM.gif` | extern (nicht geprüft) |
| MTI/mti_ft_11 | 120 | `https://upload.wikimedia.org/wikipedia/commons/0/0f/AFM_%28used%29_cantilever_in_Scanning_Electron_Microscope%2C_magnification_1000x.GIF` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 2 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 15 | `https://kluthe.com/magazin/wp-content/uploads/2023/02/Galvanisierung-850x448.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 28 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 29 | `https://upload.wikimedia.org/wikipedia/commons/8/84/Pitting_corrosion-scheme.png` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 29 | `https://upload.wikimedia.org/wikipedia/commons/b/b3/Corrosion.Pit.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 30 | `https://upload.wikimedia.org/wikipedia/commons/5/55/Crevice-corrosion_scheme.png` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 30 | `https://upload.wikimedia.org/wikipedia/commons/9/9d/Crevice_corrosion_of_316_stainless_steel_in_desalination.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 31 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Galvanic-corrosion_scheme.png` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 31 | `https://upload.wikimedia.org/wikipedia/commons/0/08/Galvanic_corrosion_of_aluminum_and_steel_in_seawater.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 32 | `https://upload.wikimedia.org/wikipedia/commons/2/28/Intergranular_corrosion.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 32 | `https://upload.wikimedia.org/wikipedia/commons/b/b4/Corrosi%C3%B3n_por_exfoliaci%C3%B3n_en_aluminio_-_01.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 33 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Stress_corrosion_cracking_revealed_by_magnetic_particles.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 33 | `https://upload.wikimedia.org/wikipedia/commons/7/72/Stress-Corrosion-Cracking-caused-by-weld-stress-01.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 35 | `https://upload.wikimedia.org/wikipedia/commons/e/e0/Pfropfenentzinkung.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 36 | `https://upload.wikimedia.org/wikipedia/commons/4/46/ErosionCorrosion.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 36 | `https://upload.wikimedia.org/wikipedia/commons/0/0c/Filiform_corrosion_on_painted_aluminum.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 53 | `https://quantec-industrieboden.de/wp-content/themes/emk_publisher/img_system/quantec/beschichtung_hover.png` | extern (nicht geprüft) |
| MTI/mti_ft_12 | 57 | `https://www.hst-oberflaechenschutz.de/images/resource/HST_Antihaft_Beispiel_6agr.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 5 | `https://upload.wikimedia.org/wikipedia/commons/5/5d/Aluminium-4.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 7 | `https://www.chalcoaluminum.com/upload/image/20230316145542_41805.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 8 | `https://www.maschinenbau-wissen.de/bilder/skripte/werkstofftechnik/aluminium-herstellung-05.PNG` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 9 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 11 | `https://upload.wikimedia.org/wikipedia/commons/b/ba/Copper_Flash_Smelting_Process_%28DE%29.svg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 12 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 12 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 13 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 13 | `https://images-of-elements.com/zinc.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 13 | `https://images-of-elements.com/lead.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 14 | `https://images-of-elements.com/tungsten-rod.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 20 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Polymerstruktur-teilkristallin.svg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 24 | `https://upload.wikimedia.org/wikipedia/commons/0/02/Polymerstruktur-engmaschig_vernetzt.svg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 25 | `https://upload.wikimedia.org/wikipedia/commons/a/a0/Polykondensation_Bakelit_1.svg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 27 | `https://upload.wikimedia.org/wikipedia/commons/7/71/Polymer_picture.svg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 30 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Kalk-Natron-Glas_2D.svg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 39 | `https://upload.wikimedia.org/wikipedia/commons/a/ab/Pentamode.png` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 48 | `https://upload.wikimedia.org/wikipedia/commons/8/86/Furniererzeugung.png` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 49 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Particle_board_close_up-vertical-f22_PNr%C2%B00100.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 50 | `https://upload.wikimedia.org/wikipedia/commons/f/fe/Spruce_plywood.JPG` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 51 | `https://upload.wikimedia.org/wikipedia/commons/7/74/STEICO_flex_Natural_Wood_Fibre_Insulation.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 64 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 64 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 65 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 68 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 69 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 70 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 71 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 72 | `https://cdn1.vogel.de/unsafe/fit-in/1000x0/images.vogel.de/vogelonline/bdb/320000/320032/original.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 73 | `https://www.bau-linke.de/wp-content/uploads/2019/02/AdobeStock_195047858-870x436.jpeg` | extern (nicht geprüft) |
| MTI/mti_ft_13 | 79 | `https://leichtbau.dlr.de/wp-content/uploads/2023/06/Instrumentierung-1-1072x536.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_14 | 1 | `https://leichtbau.dlr.de/wp-content/uploads/2023/11/Strukturversuch-scaled-2560x1280.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_15 | 1 | `https://leichtbau.dlr.de/wp-content/uploads/2023/11/Strukturversuch-scaled-2560x1280.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 1 | `https://www.hst-oberflaechenschutz.de/images/resource/HST_Antihaft_Beispiel_6agr.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 16 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 16 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 16 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 17 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 17 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 17 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 19 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 20 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 21 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 22 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 23 | `https://cdn1.vogel.de/unsafe/fit-in/1000x0/images.vogel.de/vogelonline/bdb/320000/320032/original.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 24 | `https://www.bau-linke.de/wp-content/uploads/2019/02/AdobeStock_195047858-870x436.jpeg` | extern (nicht geprüft) |
| MTI/mti_ft_16 | 30 | `https://leichtbau.dlr.de/wp-content/uploads/2023/06/Instrumentierung-1-1072x536.jpg` | extern (nicht geprüft) |
| MTI/mti_ft_17 | 1 | `https://leichtbau.dlr.de/wp-content/uploads/2023/11/Strukturversuch-scaled-2560x1280.jpg` | extern (nicht geprüft) |
| Machine_design/machine_design_snap_ring | 2 | `https://upload.wikimedia.org/wikipedia/commons/5/51/Sicherungsringe.jpg` | extern (nicht geprüft) |
| Peridynamics/pd_01 | 3 | `https://m.blog.hu/az/azenrakom/image/imported/2017-09-26/14637984/35484062_broken_tempered_glass_closeup_background_of_glass_was_smashed_stock_photo.jpg` | extern (nicht geprüft) |
| Peridynamics/pd_01 | 22 | `https://raw.githubusercontent.com/PeriHub/PeriLab.jl/main/assets/PeriLab_crack.gif` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 6 | `https://assets.weforum.org/editor/O0kfISVKT3B1KgiiJecM2jpNSGbWr4ZEFo8s4huwCFs.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 10 | `https://bahnblogstelle.com/wp-content/uploads/2026/06/2026-06-SN-Leipzig-Hitze-Sommer-Strassenbahn-Schaeden-Bitumen-verfluessigt__c__dpa-Heiko-Rebsch-1024x576.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 10 | `https://i0.gmx.net/image/280/32993280,pd=2/hitze-beschaedigt-betonplatten-autobahn-a10.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 23 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Gu%C3%9Fteil_2007.gif` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 23 | `https://upload.wikimedia.org/wikipedia/commons/2/2e/LPD_22_MAR_2010.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 24 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 25 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 25 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 25 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 26 | `https://upload.wikimedia.org/wikipedia/commons/c/ca/Langstab-Isolator_110_kV.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 27 | `https://upload.wikimedia.org/wikipedia/commons/1/15/Magnifying_Glass_Photo.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 50 | `https://upload.wikimedia.org/wikipedia/commons/6/65/Querkontraktion_am_einachsig_gezogenen_Stab.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_01 | 56 | `https://upload.wikimedia.org/wikipedia/commons/f/f3/Silly_putty_dripping.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 1 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 3 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 5 | `https://upload.wikimedia.org/wikipedia/commons/0/00/Periodensystem_Einfach.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 9 | `https://wisc.pb.unizin.org/app/uploads/sites/564/2020/06/Unit01Day06-H2MoleculeEvsBondLengthFinal.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 14 | `https://upload.wikimedia.org/wikipedia/commons/c/c5/NaCl-Obtenci%C3%B3n-2.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 17 | `https://upload.wikimedia.org/wikipedia/commons/d/d7/Calcium-fluoride-3D-ionic.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 38 | `https://upload.wikimedia.org/wikipedia/commons/4/41/Nuvola_di_elettroni.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 56 | `https://upload.wikimedia.org/wikipedia/commons/c/cf/Forze_di_London.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 63 | `https://upload.wikimedia.org/wikipedia/commons/1/1a/Acetic_Acid_Hydrogenbridge_V.2.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 68 | `https://upload.wikimedia.org/wikipedia/commons/1/19/Lego_bricks.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 69 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Bundesarchiv_Bild_183-P0619-306%2C_Trabant_601.jpg/640px-Bundesarchiv_Bild_183-P0619-306%2C_Trabant_601.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 70 | `https://upload.wikimedia.org/wikipedia/commons/5/5b/Graphene-graphite_relation.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_02 | 71 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Circular_HEPA_air_filter_%26_activated_carbon_filter_%281%29.jpg/640px-Circular_HEPA_air_filter_%26_activated_carbon_filter_%281%29.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 10 | `https://www.tec-science.com/wp-content/uploads/2021/02/en-deformation-lattice-structure-ductility.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 11 | `https://upload.wikimedia.org/wikipedia/commons/d/d5/Miller_Indices_Felix_Kling.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 13 | `https://www.edelmetallschmiede.ch/wp-content/uploads/2018/05/Gefuege1.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 14 | `https://www.edelmetallschmiede.ch/wp-content/uploads/2018/05/Gefuege1.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 20 | `https://upload.wikimedia.org/wikipedia/commons/f/fe/Spruce_plywood.JPG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 20 | `https://upload.wikimedia.org/wikipedia/commons/0/03/14-05-28-LEGO-by-RalfR-061.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 26 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Kettenwachstum.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 27 | `https://upload.wikimedia.org/wikipedia/commons/0/0d/LDPE_bottle.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 27 | `https://upload.wikimedia.org/wikipedia/commons/c/c7/Mint_box_polypropylene_lid.JPG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 30 | `https://cdn1.slideserve.com/3117708/slide1-l.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 35 | `https://upload.wikimedia.org/wikipedia/commons/4/4b/Silica.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 41 | `https://upload.wikimedia.org/wikipedia/commons/2/22/Schema_-_n-dotiertes_Silicium.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 41 | `https://upload.wikimedia.org/wikipedia/commons/0/0d/Schema_-_p-dotiertes_Silicium.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 43 | `https://upload.wikimedia.org/wikipedia/commons/7/77/Versetzung_im_2D-Kristall.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 44 | `https://upload.wikimedia.org/wikipedia/commons/9/99/Dislocation_edge_d2.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 44 | `https://upload.wikimedia.org/wikipedia/commons/5/52/Dislocation_screw_e.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 50 | `https://www.struers.com/-/media/Struers-media-library/Knowledge/Materials/Grain-structures/FIg-0A-974x732-px.jpg?lm=20191009T054854Z&h=732&w=974&hash=4504C0AA9A9B6DEB6BDF91CC93EDF46ED9AADF75` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 64 | `https://upload.wikimedia.org/wikipedia/commons/6/64/Spgs-Dehnungs-Kurve_Dehngrenze.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 66 | `https://upload.wikimedia.org/wikipedia/commons/6/6e/Spgs-Dehnungs-Kurve_Streckgrenze.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 68 | `https://leichtbau.dlr.de/wp-content/uploads/2022/03/boom_blank_be.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 69 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 70 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_03 | 71 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 11 | `https://upload.wikimedia.org/wikipedia/commons/a/a8/114_once_an_iceberg_now_a_Growler_and_a_scupture_V-P_%28cropped%29.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 18 | `https://upload.wikimedia.org/wikipedia/commons/5/58/Cementite.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 20 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 21 | `https://upload.wikimedia.org/wikipedia/commons/a/a7/Vanadium-bar.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 21 | `https://upload.wikimedia.org/wikipedia/commons/5/5e/AlubronzeCuAl20v500.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 22 | `https://upload.wikimedia.org/wikipedia/commons/a/a7/Gefuegebildung.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 35 | `https://tse1.mm.bing.net/th/id/OIP.tK_WZq_J28dNU-D5WwcJhwHaC8?pid=Api` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 35 | `https://s3.eu-central-1.amazonaws.com/weka-alps-media/media/factory/_1200x630_crop_center-center_82_none/4687.png?mtime=1640248699` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_04 | 43 | `https://wiki.arnold-horsch.de/images/a/a5/16MnCrS5-CRIDA_Gr%C3%BCn.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_05 | 1 | `https://wiki.arnold-horsch.de/images/6/6e/EKD-1.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_05 | 9 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_05 | 28 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_05 | 44 | `https://www.giessereilexikon.com/uploads/tx_d3ency/687-02.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_05 | 45 | `https://upload.wikimedia.org/wikipedia/commons/b/b9/Peritektikum.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 1 | `https://wiki.arnold-horsch.de/images/6/6e/EKD-1.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 15 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 16 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 22 | `https://upload.wikimedia.org/wikipedia/commons/b/be/Ductility.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 23 | `https://upload.wikimedia.org/wikipedia/commons/b/be/Ductility.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 27 | `https://upload.wikimedia.org/wikipedia/commons/5/54/GraphitGitter4.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 33 | `https://upload.wikimedia.org/wikipedia/commons/a/ac/Primaerzementit.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 35 | `https://upload.wikimedia.org/wikipedia/de/c/c8/Perlit.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 36 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-eisen-kohlenstoff-diagramm-anteile-vollstaendig.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 42 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-eisen-kohlenstoff-diagramm-anteile-vollstaendig.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 48 | `https://upload.wikimedia.org/wikipedia/commons/f/fa/Steel_035_water_quenched.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 49 | `https://upload.wikimedia.org/wikipedia/commons/5/54/Bain%27sches_Modell_der_marten-sitischen_Umwandlung.gif` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 50 | `https://upload.wikimedia.org/wikipedia/commons/2/20/Martensit_-_Oberfl%C3%A4chenreliefbildung.gif` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 53 | `https://upload.wikimedia.org/wikipedia/commons/0/00/522OB80Si10_450.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 54 | `https://upload.wikimedia.org/wikipedia/commons/0/00/522OB80Si10_450.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 55 | `https://upload.wikimedia.org/wikipedia/commons/0/00/522OB80Si10_450.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 70 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-eisen-kohlenstoff-diagramm-anteile-vollstaendig.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 73 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-druckversuch-druckspannung-stauchungs-diagramm.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 75 | `https://www.giessereilexikon.com/uploads/tx_d3ency/189-01.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 76 | `https://www.giessereilexikon.com/uploads/tx_d3ency/189-01.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 77 | `https://www.gsl-metallhandel.de/images/gusseisen-mit-lamellengraphit-maschinengeformt.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 79 | `https://matdania.com/wp-content/uploads/2017/04/Nodular_Iron.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 80 | `https://matdania.com/wp-content/uploads/2017/04/Nodular_Iron.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_06 | 83 | `https://www.giessereilexikon.com/uploads/tx_d3ency/190-07.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_07 | 71 | `https://upload.wikimedia.org/wikipedia/commons/4/42/Gears_large.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_07 | 74 | `http://wiki.arnold-horsch.de/images/3/36/Flamm-1.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_07 | 75 | `http://wiki.arnold-horsch.de/images/3/36/Flamm-1.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_07 | 76 | `http://wiki.arnold-horsch.de/images/c/c8/Induktion-1.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 4 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Sleeping_students.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 6 | `https://upload.wikimedia.org/wikipedia/commons/b/b2/Fatigue_Test_on_Fuselage_of_Comet_1_G-ALYU_%2827698073420%29.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 7 | `https://upload.wikimedia.org/wikipedia/commons/1/1e/Aloha_Airlines_Flight_243_fuselage.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 11 | `https://leichtbau.dlr.de/wp-content/uploads/2021/11/Abbildung-2_Innovationsbericht_Wasserstofftank_CG06.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 14 | `https://upload.wikimedia.org/wikipedia/commons/1/1c/Woehlerlinie.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 24 | `https://www.ing-hanke.de/wp-content/uploads/2022/05/Fatigue_Bereiche.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 26 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-erstellung.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 27 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-spannungsverhaeltnis.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 28 | `https://www.ing-hanke.de/wp-content/uploads/2020/03/Dauerfestigkeitsschaulbild_Smith-Diagramm.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 30 | `https://upload.wikimedia.org/wikipedia/commons/9/96/Pedalarm_Bruch.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 30 | `https://farm6.staticflickr.com/5522/12140479094_6f746014ab_z.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 32 | `https://www.maschinenbau-wissen.de/bilder/skripte/mechanik/kerbspannung-01.PNG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 34 | `https://www.ing-hanke.de/wp-content/uploads/2020/03/Abminderungsfaktoren_Dauerfestigkeit_Rauheit_Sproedheit_Stahl.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 43 | `https://upload.wikimedia.org/wikipedia/commons/3/31/Rt%2BRv%2BRp.gif` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 45 | `https://encyclopedia.pub/media/item_content/202209/6333de2d03ef5energies-15-05672-g008.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 48 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 52 | `https://media.springernature.com/original/springer-static/image/chp:10.1007%2F978-3-658-17851-2_4/MediaObjects/299062_3_De_4_Fig17_HTML.gif` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 55 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig1_HTML.gif?as=webp` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 56 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig10_HTML.gif?as=webp` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 57 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig10_HTML.gif?as=webp` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 59 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Cavitation.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 61 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 62 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 71 | `https://upload.wikimedia.org/wikipedia/commons/thumb/4/48/Question_mark_alternate.svg/1200px-Question_mark_alternate.svg.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_08 | 71 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Smith2.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 1 | `https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 7 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Ratte-Vache.jpeg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 8 | `https://upload.wikimedia.org/wikipedia/commons/c/cb/Paramecium.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 9 | `https://espirituracer.com/archivos/2018/06/crash-test-volvo-855x463.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 16 | `https://upload.wikimedia.org/wikipedia/commons/0/0c/Inspekt_desk_50kN_IMGP8563.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 16 | `https://upload.wikimedia.org/wikipedia/commons/6/6f/Al_tensile_test.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 18 | `https://www.zwickroell.com/fileadmin/_processed_/2/7/csm_ASTME8_Probenkoerper_mit_Massen_a69594facc.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 18 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Cruciform.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 18 | `https://upload.wikimedia.org/wikipedia/commons/3/30/Pruefstaebchen.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 22 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/28/Deroulement_rupture_ductile.svg/1920px-Deroulement_rupture_ductile.svg.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 38 | `https://wiki.polymerservice-merseburg.de/images/thumb/d/df/Rissoeffnungsmoden.jpg/600px-Rissoeffnungsmoden.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 63 | `https://sentin.ai/wp-content/uploads/2020/08/POD-Curve-768x768.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 64 | `https://upload.wikimedia.org/wikipedia/commons/4/44/Kohlenstofffasermatte.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 68 | `https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Ressuage_principe_2.svg/330px-Ressuage_principe_2.svg.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 72 | `https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig1/AS:297342013067264@1447903268377/Plate-and-actuator_W640.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 72 | `https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig3/AS:297342013067266@1447903268956/The-continues-debonding-region-A-shown-by-C-T-images-in-several-frames-see-Fig-2_W640.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 77 | `https://www.researchgate.net/profile/Andrzej-Rysak/publication/291827506/figure/fig4/AS:322054793515011@1453795254691/Modal-analysis-of-the-vibrating-beam-in-the-fixed-mass-case-The-corresponding-bending_W640.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 77 | `https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Modal_testing-detail.tif/lossy-page1-489px-Modal_testing-detail.tif.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 79 | `https://upload.wikimedia.org/wikipedia/commons/0/07/Overview_Seismic_Waves.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 81 | `https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 82 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Wave_group.gif` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 89 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/UT_principe.svg/660px-UT_principe.svg.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 90 | `https://upload.wikimedia.org/wikipedia/commons/0/08/Swing_shaft_spline_cracking.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 92 | `https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-2-DE.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 93 | `https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-1-DE.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 95 | `https://wiki.polymerservice-merseburg.de/images/4/40/A_bild.JPG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 96 | `https://www.spektrum.de/lexika/images/physik/fff925_w.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 97 | `https://upload.wikimedia.org/wikipedia/de/1/1f/C-bild-2.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 98 | `https://wiki.polymerservice-merseburg.de/images/a/a7/D_Bild_Technik-4.JPG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 98 | `https://wiki.polymerservice-merseburg.de/images/a/af/D_Bild_Technik-1.JPG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 99 | `https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 107 | `https://www.geosig.com/images/page_image_111.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig5.jpeg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig4.jpeg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig2.jpeg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 110 | `https://onlinelibrary.wiley.com/cms/asset/7f3901c5-5735-4b5f-8ce1-655b4e3fcfe7/mfig001.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 112 | `https://www.researchgate.net/profile/Joseph-Morlier/publication/233854676/figure/fig3/AS:339754907389955@1458015290184/Modal-Assurance-Criteria-MAC-of-modeshapes-of-undamaged-plate-Vs-damaged-plate-gives-no_W640.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 113 | `https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 117 | `https://www.ikts.fraunhofer.de/de/abteilungen/werkstoff_prozesscharakterisierung/korrelative_mikroskopie_und_materialdaten/fa_multiskalige-3D-analytik_datenkorrelation_und_praeparation_in_der_halbleiterentwicklung/jcr:content/contentPar/sectioncomponent_cop/sectionParsys/imagerow/imageComponent1/image.img.4col.jpg/1683533051397/39-4-3d-detailansicht-eines-cpu-chips.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 118 | `https://static1.olympus-ims.com/data/Image/appnotes/GrainSizeAnalysis_AppNote_img4_rev.jpg?rev=9463` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 119 | `https://upload.wikimedia.org/wikipedia/commons/e/ef/Funktionsprinzip_REM.gif` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_09 | 120 | `https://upload.wikimedia.org/wikipedia/commons/0/0f/AFM_%28used%29_cantilever_in_Scanning_Electron_Microscope%2C_magnification_1000x.GIF` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 1 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 15 | `https://kluthe.com/magazin/wp-content/uploads/2023/02/Galvanisierung-850x448.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 28 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 29 | `https://upload.wikimedia.org/wikipedia/commons/8/84/Pitting_corrosion-scheme.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 29 | `https://upload.wikimedia.org/wikipedia/commons/b/b3/Corrosion.Pit.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 30 | `https://upload.wikimedia.org/wikipedia/commons/5/55/Crevice-corrosion_scheme.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 30 | `https://upload.wikimedia.org/wikipedia/commons/9/9d/Crevice_corrosion_of_316_stainless_steel_in_desalination.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 31 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Galvanic-corrosion_scheme.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 31 | `https://upload.wikimedia.org/wikipedia/commons/0/08/Galvanic_corrosion_of_aluminum_and_steel_in_seawater.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 32 | `https://upload.wikimedia.org/wikipedia/commons/2/28/Intergranular_corrosion.JPG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 32 | `https://upload.wikimedia.org/wikipedia/commons/b/b4/Corrosi%C3%B3n_por_exfoliaci%C3%B3n_en_aluminio_-_01.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 33 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Stress_corrosion_cracking_revealed_by_magnetic_particles.JPG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 33 | `https://upload.wikimedia.org/wikipedia/commons/7/72/Stress-Corrosion-Cracking-caused-by-weld-stress-01.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 35 | `https://upload.wikimedia.org/wikipedia/commons/e/e0/Pfropfenentzinkung.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 36 | `https://upload.wikimedia.org/wikipedia/commons/4/46/ErosionCorrosion.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_10 | 36 | `https://upload.wikimedia.org/wikipedia/commons/0/0c/Filiform_corrosion_on_painted_aluminum.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 5 | `https://upload.wikimedia.org/wikipedia/commons/5/5d/Aluminium-4.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 7 | `https://www.chalcoaluminum.com/upload/image/20230316145542_41805.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 8 | `https://www.maschinenbau-wissen.de/bilder/skripte/werkstofftechnik/aluminium-herstellung-05.PNG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 9 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 11 | `https://upload.wikimedia.org/wikipedia/commons/b/ba/Copper_Flash_Smelting_Process_%28DE%29.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 12 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 12 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 13 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 13 | `https://images-of-elements.com/zinc.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 13 | `https://images-of-elements.com/lead.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 14 | `https://images-of-elements.com/tungsten-rod.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 20 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Polymerstruktur-teilkristallin.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 24 | `https://upload.wikimedia.org/wikipedia/commons/0/02/Polymerstruktur-engmaschig_vernetzt.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 25 | `https://upload.wikimedia.org/wikipedia/commons/a/a0/Polykondensation_Bakelit_1.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 27 | `https://upload.wikimedia.org/wikipedia/commons/7/71/Polymer_picture.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 30 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Kalk-Natron-Glas_2D.svg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 39 | `https://upload.wikimedia.org/wikipedia/commons/a/ab/Pentamode.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 48 | `https://upload.wikimedia.org/wikipedia/commons/8/86/Furniererzeugung.png` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 49 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Particle_board_close_up-vertical-f22_PNr%C2%B00100.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 50 | `https://upload.wikimedia.org/wikipedia/commons/f/fe/Spruce_plywood.JPG` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 51 | `https://upload.wikimedia.org/wikipedia/commons/7/74/STEICO_flex_Natural_Wood_Fibre_Insulation.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 64 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 64 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 65 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 68 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 69 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 70 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 71 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 72 | `https://cdn1.vogel.de/unsafe/fit-in/1000x0/images.vogel.de/vogelonline/bdb/320000/320032/original.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 73 | `https://www.bau-linke.de/wp-content/uploads/2019/02/AdobeStock_195047858-870x436.jpeg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_11 | 79 | `https://leichtbau.dlr.de/wp-content/uploads/2023/06/Instrumentierung-1-1072x536.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 8 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 8 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 8 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 9 | `https://balticcarbon.de/wp-content/uploads/1-4.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 9 | `https://shop.flachs.de/wp-content/uploads/sites/2/2013/05/LangflachsGebleichZopfShop.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 9 | `https://img.directindustry.de/images_di/photo-mg/193131-12102231.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 11 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 12 | `https://plasticker.de/images/news/11441_f.03.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 13 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 14 | `https://airbus-h.assetsadobe2.com/is/image/content/dam/products-and-solutions/structure/A350_forward_fuselage.jpg?wid=1920&fit=fit,1&qlt=85,0` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 15 | `https://cdn1.vogel.de/unsafe/fit-in/1000x0/images.vogel.de/vogelonline/bdb/320000/320032/original.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 16 | `https://www.bau-linke.de/wp-content/uploads/2019/02/AdobeStock_195047858-870x436.jpeg` | extern (nicht geprüft) |
| Werkstofftechnik_1/wst_mb_12 | 22 | `https://leichtbau.dlr.de/wp-content/uploads/2023/06/Instrumentierung-1-1072x536.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v01_bindungen | 9 | `https://upload.wikimedia.org/wikipedia/commons/0/00/Periodensystem_Einfach.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v01_bindungen | 14 | `https://upload.wikimedia.org/wikipedia/commons/5/51/12-6-Lennard-Jones-Potential.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v01_bindungen | 24 | `https://upload.wikimedia.org/wikipedia/commons/5/51/12-6-Lennard-Jones-Potential.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v01_bindungen | 54 | `https://upload.wikimedia.org/wikipedia/commons/e/e4/Material-comparison--strength-vs-density_plain.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v02_festigkeit_plastizitaet | 4 | `https://upload.wikimedia.org/wikipedia/commons/d/d6/Kristallstruktur_Zirconium%28IV%29-oxid.png` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v04_thermisch_elektrisch | 25 | `https://upload.wikimedia.org/wikipedia/commons/2/27/B%C3%A4ndermodell-Potentialt%C3%B6pfe-Mg.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v04_thermisch_elektrisch | 29 | `https://upload.wikimedia.org/wikipedia/commons/2/23/B%C3%A4ndermodell_eines_Nichtleiters_mit_Leitungsband_und_Valenzband.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v04_thermisch_elektrisch | 29 | `https://upload.wikimedia.org/wikipedia/commons/a/a3/B%C3%A4ndermodell_eines_Halbleiters_mit_Leitungsband_und_Valenzband.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v04_thermisch_elektrisch | 29 | `https://upload.wikimedia.org/wikipedia/commons/d/db/B%C3%A4ndermodell_eines_Leiters_mit_Leitungsband_und_Valenzband.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v07_ekd | 25 | `https://upload.wikimedia.org/wikipedia/de/c/c8/Perlit.png` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v07_ekd | 34 | `https://upload.wikimedia.org/wikipedia/commons/c/c5/Bainit_Karbidausscheidung.gif` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v07_ekd | 35 | `https://upload.wikimedia.org/wikipedia/commons/7/7a/518UB80Si10_250.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v10_ermuedung_rissbildung | 5 | `https://upload.wikimedia.org/wikipedia/commons/b/b2/Fatigue_Test_on_Fuselage_of_Comet_1_G-ALYU_%2827698073420%29.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v10_ermuedung_rissbildung | 6 | `https://upload.wikimedia.org/wikipedia/commons/1/1e/Aloha_Airlines_Flight_243_fuselage.png` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v10_ermuedung_rissbildung | 20 | `https://materialmagazin.com/images/bilder/labor/Brucharten-450px_0.png` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v10_ermuedung_rissbildung | 31 | `https://turbineblade.net/wp-content/uploads/2024/12/Hot-corrosion-fatigue-failure-of-turbine-blades.png` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v10_ermuedung_rissbildung | 32 | `https://fatigue-life.com/wp-content/uploads/2019/11/rotor_disc-600x760.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v10_ermuedung_rissbildung | 55 | `https://upload.wikimedia.org/wikipedia/commons/6/6f/Crack_propagation_curve_Paris%27_law.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v11_faserverbund | 39 | `http://www.payer.de/manu/manu02025.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v11_faserverbund | 39 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Aramid_fiber2.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v11_faserverbund | 40 | `https://upload.wikimedia.org/wikipedia/commons/e/e2/Glasfaser_Roving.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v11_faserverbund | 40 | `https://upload.wikimedia.org/wikipedia/commons/2/21/Baustahlkorrosion.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v11_faserverbund | 51 | `https://industrieanzeiger.industrie.de/wp-content/uploads/M/u/Mubea02_C1FB8B31-6B49-4D1B-B3EA-530A93A41159.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v11_faserverbund | 76 | `https://leichtbau.dlr.de/wp-content/uploads/2019/10/Garbade_Illu_IB19-1-2000x1158.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v13_zfp | 31 | `https://www.ndt.net/article/dgzfp03/papers/v49/fig6.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 7 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Gu%C3%9Fteil_2007.gif` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 7 | `https://upload.wikimedia.org/wikipedia/commons/2/2e/LPD_22_MAR_2010.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 8 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 9 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 9 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 9 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 10 | `https://upload.wikimedia.org/wikipedia/commons/c/ca/Langstab-Isolator_110_kV.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 11 | `https://upload.wikimedia.org/wikipedia/commons/1/15/Magnifying_Glass_Photo.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 12 | `https://leichtbau.dlr.de/wp-content/uploads/2022/03/boom_blank_be.png` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 13 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 15 | `https://upload.wikimedia.org/wikipedia/commons/0/00/Periodensystem_Einfach.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v14_wiederholung | 18 | `https://upload.wikimedia.org/wikipedia/commons/4/41/Nuvola_di_elettroni.svg` | extern (nicht geprüft) |
| Werkstofftechnik_2/wst2_mb_v17_mechanische_kenngroessen | 1 | `https://upload.wikimedia.org/wikipedia/commons/thumb/b/b9/Konstruktionsst%C3%A5l.JPG/220px-Konstruktionsst%C3%A5l.JPG` | extern (nicht geprüft) |
| composites_02 | 16 | `http://www.payer.de/manu/manu02025.jpg` | extern (nicht geprüft) |
| composites_02 | 16 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Aramid_fiber2.jpg` | extern (nicht geprüft) |
| composites_02 | 17 | `https://upload.wikimedia.org/wikipedia/commons/e/e2/Glasfaser_Roving.jpg` | extern (nicht geprüft) |
| composites_02 | 17 | `https://upload.wikimedia.org/wikipedia/commons/2/21/Baustahlkorrosion.jpg` | extern (nicht geprüft) |
| composites_02 | 28 | `https://industrieanzeiger.industrie.de/wp-content/uploads/M/u/Mubea02_C1FB8B31-6B49-4D1B-B3EA-530A93A41159.jpg` | extern (nicht geprüft) |
| composites_02 | 58 | `https://leichtbau.dlr.de/wp-content/uploads/2019/10/Garbade_Illu_IB19-1-2000x1158.jpg` | extern (nicht geprüft) |
| fracture_and_fatigue_01 | 6 | `https://leichtbau.dlr.de/wp-content/uploads/2021/11/Abbildung-2_Innovationsbericht_Wasserstofftank_CG06.png` | extern (nicht geprüft) |
| fracture_and_fatigue_01 | 8 | `https://upload.wikimedia.org/wikipedia/commons/1/1c/Woehlerlinie.png` | extern (nicht geprüft) |
| fracture_and_fatigue_01 | 8 | `https://upload.wikimedia.org/wikipedia/commons/6/64/Spgs-Dehnungs-Kurve_Dehngrenze.svg` | extern (nicht geprüft) |
| fracture_and_fatigue_01 | 11 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-erstellung.jpg` | extern (nicht geprüft) |
| fracture_and_fatigue_01 | 12 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-spannungsverhaeltnis.jpg` | extern (nicht geprüft) |
| fracture_and_fatigue_01 | 13 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Smith2.svg` | extern (nicht geprüft) |
| fracture_and_fatigue_01 | 14 | `https://upload.wikimedia.org/wikipedia/commons/9/96/Pedalarm_Bruch.jpg` | extern (nicht geprüft) |
| fracture_and_fatigue_01 | 14 | `https://farm6.staticflickr.com/5522/12140479094_6f746014ab_z.jpg` | extern (nicht geprüft) |
| gju_01 | 1 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| gju_01 | 3 | `https://upload.wikimedia.org/wikipedia/commons/0/00/Periodensystem_Einfach.svg` | extern (nicht geprüft) |
| gju_01 | 10 | `https://wisc.pb.unizin.org/app/uploads/sites/564/2020/06/Unit01Day06-H2MoleculeEvsBondLengthFinal.png` | extern (nicht geprüft) |
| gju_01 | 15 | `https://upload.wikimedia.org/wikipedia/commons/c/c5/NaCl-Obtenci%C3%B3n-2.svg` | extern (nicht geprüft) |
| gju_01 | 18 | `https://upload.wikimedia.org/wikipedia/commons/d/d7/Calcium-fluoride-3D-ionic.png` | extern (nicht geprüft) |
| gju_01 | 38 | `https://upload.wikimedia.org/wikipedia/commons/4/41/Nuvola_di_elettroni.svg` | extern (nicht geprüft) |
| gju_01 | 55 | `https://upload.wikimedia.org/wikipedia/commons/c/cf/Forze_di_London.png` | extern (nicht geprüft) |
| gju_01 | 62 | `https://upload.wikimedia.org/wikipedia/commons/1/1a/Acetic_Acid_Hydrogenbridge_V.2.svg` | extern (nicht geprüft) |
| gju_01 | 67 | `https://upload.wikimedia.org/wikipedia/commons/1/19/Lego_bricks.jpg` | extern (nicht geprüft) |
| gju_01 | 68 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Bundesarchiv_Bild_183-P0619-306%2C_Trabant_601.jpg/640px-Bundesarchiv_Bild_183-P0619-306%2C_Trabant_601.jpg` | extern (nicht geprüft) |
| gju_01 | 69 | `https://upload.wikimedia.org/wikipedia/commons/5/5b/Graphene-graphite_relation.svg` | extern (nicht geprüft) |
| gju_01 | 70 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Circular_HEPA_air_filter_%26_activated_carbon_filter_%281%29.jpg/640px-Circular_HEPA_air_filter_%26_activated_carbon_filter_%281%29.jpg` | extern (nicht geprüft) |
| gju_01_questions | 1 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| gju_mech | 1 | `https://upload.wikimedia.org/wikipedia/commons/1/1d/KragbalkenA.png` | extern (nicht geprüft) |
| gju_mech | 5 | `https://upload.wikimedia.org/wikipedia/commons/c/cd/Elmer-pump-heatequation.png` | extern (nicht geprüft) |
| gju_mech | 6 | `https://biomec.upc.edu/wp-content/uploads/2016/09/biomechanics-multibody-600.png` | extern (nicht geprüft) |
| gju_mech | 7 | `https://leichtbau.dlr.de/wp-content/uploads/2021/03/wind-scaled-1000x423.bmp` | extern (nicht geprüft) |
| gju_research | 4 | `https://m.blog.hu/az/azenrakom/image/imported/2017-09-26/14637984/35484062_broken_tempered_glass_closeup_background_of_glass_was_smashed_stock_photo.jpg` | extern (nicht geprüft) |
| gju_research | 23 | `https://raw.githubusercontent.com/PeriHub/PeriLab.jl/main/assets/PeriLab_crack.gif` | extern (nicht geprüft) |
| material_science_de_lecture_01 | 27 | `../assets/Figures/Einheitszelle.png` | fehlt |
| material_science_de_lecture_01 | 32 | `https://upload.wikimedia.org/wikipedia/commons/7/77/Versetzung_im_2D-Kristall.svg` | extern (nicht geprüft) |
| material_science_de_lecture_01 | 33 | `https://www.struers.com/-/media/Struers-media-library/Knowledge/Materials/Grain-structures/FIg-0A-974x732-px.jpg?lm=20191009T054854Z&h=732&w=974&hash=4504C0AA9A9B6DEB6BDF91CC93EDF46ED9AADF75` | extern (nicht geprüft) |
| material_science_de_lecture_01 | 40 | `https://upload.wikimedia.org/wikipedia/commons/6/64/Spgs-Dehnungs-Kurve_Dehngrenze.svg` | extern (nicht geprüft) |
| material_science_de_lecture_01 | 41 | `https://upload.wikimedia.org/wikipedia/commons/6/6e/Spgs-Dehnungs-Kurve_Streckgrenze.svg` | extern (nicht geprüft) |
| material_science_de_lecture_01 | 44 | `https://leichtbau.dlr.de/wp-content/uploads/2022/03/boom_blank_be.png` | extern (nicht geprüft) |
| material_science_de_lecture_01 | 57 | `https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/McCree-Kurve_Keramik-Metallhalogenid-Lampe_DE.svg/1920px-McCree-Kurve_Keramik-Metallhalogenid-Lampe_DE.svg.png` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 1 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 2 | `https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/Zeche-Zollern_2132.JPG/1920px-Zeche-Zollern_2132.JPG` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 3 | `https://s3.amazonaws.com/static.wd7.us/5/55/Rust03102006.JPG` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 3 | `https://upload.wikimedia.org/wikipedia/commons/8/88/County_Fire_Office_roof.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 7 | `https://upload.wikimedia.org/wikipedia/commons/c/c7/Galvanische_Zelle_2009-02-08.svg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 8 | `https://kluthe.com/magazin/wp-content/uploads/2023/02/Galvanisierung-850x448.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 9 | `https://i.stack.imgur.com/hGbnD.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 13 | `https://upload.wikimedia.org/wikipedia/commons/9/97/Korrosion.svg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 15 | `https://www.hausjournal.net/wp-content/uploads/Was-ist-Korrosion-720x480.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 16 | `https://upload.wikimedia.org/wikipedia/commons/8/84/Pitting_corrosion-scheme.png` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 16 | `https://upload.wikimedia.org/wikipedia/commons/b/b3/Corrosion.Pit.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 18 | `https://upload.wikimedia.org/wikipedia/commons/2/28/Intergranular_corrosion.JPG` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 22 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Sleeping_students.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 24 | `https://leichtbau.dlr.de/wp-content/uploads/2021/11/Abbildung-2_Innovationsbericht_Wasserstofftank_CG06.png` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 26 | `https://upload.wikimedia.org/wikipedia/commons/1/1c/Woehlerlinie.png` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 26 | `https://upload.wikimedia.org/wikipedia/commons/6/64/Spgs-Dehnungs-Kurve_Dehngrenze.svg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 27 | `https://upload.wikimedia.org/wikipedia/commons/9/96/Pedalarm_Bruch.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 31 | `https://media.springernature.com/original/springer-static/image/chp:10.1007%2F978-3-658-17851-2_4/MediaObjects/299062_3_De_4_Fig17_HTML.gif` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 32 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig1_HTML.gif?as=webp` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 32 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig10_HTML.gif?as=webp` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 34 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Cavitation.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 35 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 39 | `Figures/EKD_farbe.png` | fehlt |
| material_science_de_lecture_02 | 56 | `http://wiki.arnold-horsch.de/images/3/36/Flamm-1.png` | extern (nicht geprüft) |
| material_science_de_lecture_02 | 56 | `http://wiki.arnold-horsch.de/images/c/c8/Induktion-1.png` | extern (nicht geprüft) |
| material_science_de_lecture_03 | 1 | `https://html.scirp.org/file/75341x12.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 1 | `https://leichtbau.dlr.de/wp-content/uploads/2023/11/Strukturversuch-scaled-2560x1280.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 2 | `https://leichtbau.dlr.de/wp-content/uploads/2023/11/Strukturversuch-scaled-2560x1280.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 6 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Ratte-Vache.jpeg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 7 | `https://upload.wikimedia.org/wikipedia/commons/c/cb/Paramecium.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 8 | `https://espirituracer.com/archivos/2018/06/crash-test-volvo-855x463.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 15 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/9c/Strain_gauge_-.jpg/1024px-Strain_gauge_-.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 16 | `https://sp-ao.shortpixel.ai/client/to_webp,q_lossy,ret_img,w_442/https://clm-engineering.com/wp-content/uploads/2020/06/Unbenannt2.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 22 | `https://de.mathworks.com/discovery/fft/_jcr_content/mainParsys/image.adapt.full.medium.jpg/1680761244598.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 27 | `https://wiki.polymerservice-merseburg.de/images/thumb/d/df/Rissoeffnungsmoden.jpg/600px-Rissoeffnungsmoden.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 29 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/22/Tensile_testing_on_a_coir_composite.jpg/800px-Tensile_testing_on_a_coir_composite.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 30 | `https://www.zwickroell.com/fileadmin/_processed_/2/7/csm_ASTME8_Probenkoerper_mit_Massen_a69594facc.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 30 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Cruciform.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 32 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/28/Deroulement_rupture_ductile.svg/1920px-Deroulement_rupture_ductile.svg.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 54 | `https://sentin.ai/wp-content/uploads/2020/08/POD-Curve-768x768.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 55 | `https://upload.wikimedia.org/wikipedia/commons/4/44/Kohlenstofffasermatte.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 57 | `https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Ressuage_principe_2.svg/330px-Ressuage_principe_2.svg.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 58 | `https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig1/AS:297342013067264@1447903268377/Plate-and-actuator_W640.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 58 | `https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig3/AS:297342013067266@1447903268956/The-continues-debonding-region-A-shown-by-C-T-images-in-several-frames-see-Fig-2_W640.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 61 | `https://www.researchgate.net/profile/Andrzej-Rysak/publication/291827506/figure/fig4/AS:322054793515011@1453795254691/Modal-analysis-of-the-vibrating-beam-in-the-fixed-mass-case-The-corresponding-bending_W640.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 61 | `https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Modal_testing-detail.tif/lossy-page1-489px-Modal_testing-detail.tif.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 63 | `https://upload.wikimedia.org/wikipedia/commons/0/07/Overview_Seismic_Waves.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 66 | `https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 67 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Wave_group.gif` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 68 | `../assets/Figures/polarization_2.png` | fehlt |
| material_science_de_lecture_04 | 72 | `http://std-partners.de/fileadmin/_processed_/csm_STD_HP_Ultraschall_03_18_07ef793d11.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 75 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/UT_principe.svg/660px-UT_principe.svg.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 76 | `https://upload.wikimedia.org/wikipedia/commons/0/08/Swing_shaft_spline_cracking.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 77 | `https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-2-DE.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 78 | `https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-1-DE.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 80 | `https://wiki.polymerservice-merseburg.de/images/4/40/A_bild.JPG` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 81 | `https://www.spektrum.de/lexika/images/physik/fff925_w.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 82 | `https://upload.wikimedia.org/wikipedia/de/1/1f/C-bild-2.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 83 | `https://wiki.polymerservice-merseburg.de/images/a/a7/D_Bild_Technik-4.JPG` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 83 | `https://wiki.polymerservice-merseburg.de/images/a/af/D_Bild_Technik-1.JPG` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 84 | `https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 89 | `https://www.geosig.com/images/page_image_111.png` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 90 | `https://journals.sagepub.com/cms/10.1177/1475921719837718/asset/images/large/10.1177_1475921719837718-fig17.jpeg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 91 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig5.jpeg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 91 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig4.jpeg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 91 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig2.jpeg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 92 | `https://onlinelibrary.wiley.com/cms/asset/7f3901c5-5735-4b5f-8ce1-655b4e3fcfe7/mfig001.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 94 | `https://community.sw.siemens.com/servlet/rtaImage?eid=ka6KZ00000006AW&feoid=00N4O000006Yxpf&refid=0EM4O00000112wj` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 95 | `https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 99 | `https://www.ikts.fraunhofer.de/de/abteilungen/werkstoff_prozesscharakterisierung/korrelative_mikroskopie_und_materialdaten/fa_multiskalige-3D-analytik_datenkorrelation_und_praeparation_in_der_halbleiterentwicklung/jcr:content/contentPar/sectioncomponent_cop/sectionParsys/imagerow/imageComponent1/image.img.4col.jpg/1683533051397/39-4-3d-detailansicht-eines-cpu-chips.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 100 | `https://static1.olympus-ims.com/data/Image/appnotes/GrainSizeAnalysis_AppNote_img4_rev.jpg?rev=9463` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 101 | `https://upload.wikimedia.org/wikipedia/commons/e/ef/Funktionsprinzip_REM.gif` | extern (nicht geprüft) |
| material_science_de_lecture_04 | 102 | `https://upload.wikimedia.org/wikipedia/commons/0/0f/AFM_%28used%29_cantilever_in_Scanning_Electron_Microscope%2C_magnification_1000x.GIF` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 7 | `https://upload.wikimedia.org/wikipedia/commons/5/5d/Aluminium-4.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 10 | `https://www.materialmagazin.com/images/bilder/ne-metalle/Gewinnung_von_Al-550px.png` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 12 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 14 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 14 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 14 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 15 | `https://images-of-elements.com/zinc.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 15 | `https://images-of-elements.com/lead.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 16 | `https://images-of-elements.com/tungsten-rod.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 21 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Polymerstruktur-teilkristallin.svg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 22 | `https://upload.wikimedia.org/wikipedia/commons/0/02/Polymerstruktur-engmaschig_vernetzt.svg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 23 | `https://upload.wikimedia.org/wikipedia/commons/b/b7/Polymerstruktur-weitmaschig_vernetzt.svg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 29 | `https://upload.wikimedia.org/wikipedia/commons/a/a0/Polykondensation_Bakelit_1.svg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 33 | `https://upload.wikimedia.org/wikipedia/commons/7/71/Polymer_picture.svg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 38 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Kalk-Natron-Glas_2D.svg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 44 | `http://www.hoogspanningsnet.com/wp-content/uploads/Eindsluitingen%20(Michel` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 46 | `https://upload.wikimedia.org/wikipedia/commons/a/ab/Pentamode.png` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 56 | `https://upload.wikimedia.org/wikipedia/commons/8/86/Furniererzeugung.png` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 57 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Particle_board_close_up-vertical-f22_PNr%C2%B00100.jpg` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 58 | `https://upload.wikimedia.org/wikipedia/commons/f/fe/Spruce_plywood.JPG` | extern (nicht geprüft) |
| material_science_de_lecture_05 | 59 | `https://upload.wikimedia.org/wikipedia/commons/7/74/STEICO_flex_Natural_Wood_Fibre_Insulation.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 1 | `../assets/Figures/IWES_test.jpg` | fehlt |
| mb_wst/wst_mb_01 | 2 | `../assets/styles/vorlesung.png` | fehlt |
| mb_wst/wst_mb_01 | 3 | `../assets/styles/vorlesung.png` | fehlt |
| mb_wst/wst_mb_01 | 7 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Gu%C3%9Fteil_2007.gif` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 7 | `https://upload.wikimedia.org/wikipedia/commons/2/2e/LPD_22_MAR_2010.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 8 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 9 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 9 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 9 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 10 | `http://www.hoogspanningsnet.com/wp-content/uploads/Eindsluitingen%20(Michel` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 11 | `https://upload.wikimedia.org/wikipedia/commons/1/15/Magnifying_Glass_Photo.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 12 | `https://leichtbau.dlr.de/wp-content/uploads/2022/03/boom_blank_be.png` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 13 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 16 | `https://upload.wikimedia.org/wikipedia/commons/4/41/Nuvola_di_elettroni.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 17 | `https://upload.wikimedia.org/wikipedia/commons/0/00/Periodensystem_Einfach.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 22 | `https://upload.wikimedia.org/wikipedia/commons/0/04/AtomRadialeDichte_He%2C_Ne%2CAr.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 25 | `../assets/Figures/einheitszelle.png` | fehlt |
| mb_wst/wst_mb_01 | 28 | `../assets/Figures/kfz.png` | fehlt |
| mb_wst/wst_mb_01 | 28 | `../assets/Figures/krz.png` | fehlt |
| mb_wst/wst_mb_01 | 28 | `../assets/Figures/hdp.png` | fehlt |
| mb_wst/wst_mb_01 | 32 | `../assets/Figures/Haltepunkte_knickpunkte.png` | fehlt |
| mb_wst/wst_mb_01 | 33 | `https://upload.wikimedia.org/wikipedia/commons/f/fe/Spruce_plywood.JPG` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 33 | `https://upload.wikimedia.org/wikipedia/commons/0/03/14-05-28-LEGO-by-RalfR-061.jpg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 34 | `../assets/Figures/Syndiotactic_polypropene.png` | fehlt |
| mb_wst/wst_mb_01 | 36 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Kettenwachstum.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 37 | `https://upload.wikimedia.org/wikipedia/commons/a/a0/Polykondensation_Bakelit_1.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 38 | `https://upload.wikimedia.org/wikipedia/commons/4/4d/Polyaddition_Polyurethane_V.2.1.png` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 39 | `../assets/Figures/amorph.png` | fehlt |
| mb_wst/wst_mb_01 | 41 | `../assets/Figures/ideales_gitter.png` | fehlt |
| mb_wst/wst_mb_01 | 43 | `../assets/Figures/versetzung.png` | fehlt |
| mb_wst/wst_mb_01 | 43 | `https://upload.wikimedia.org/wikipedia/commons/7/77/Versetzung_im_2D-Kristall.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 44 | `https://www.struers.com/-/media/Struers-media-library/Knowledge/Materials/Grain-structures/FIg-0A-974x732-px.jpg?lm=20191009T054854Z&h=732&w=974&hash=4504C0AA9A9B6DEB6BDF91CC93EDF46ED9AADF75` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 45 | `../assets/Figures/fragezeichen.png` | fehlt |
| mb_wst/wst_mb_01 | 48 | `../assets/Figures/Beispiel_plast.bmp` | fehlt |
| mb_wst/wst_mb_01 | 51 | `https://upload.wikimedia.org/wikipedia/commons/6/64/Spgs-Dehnungs-Kurve_Dehngrenze.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 52 | `https://upload.wikimedia.org/wikipedia/commons/6/6e/Spgs-Dehnungs-Kurve_Streckgrenze.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 56 | `../assets/Figures/xyz.png` | fehlt |
| mb_wst/wst_mb_01 | 60 | `../assets/Figures/Normalspannung.gif` | fehlt |
| mb_wst/wst_mb_01 | 61 | `../assets/Figures/Schubspannung.gif` | fehlt |
| mb_wst/wst_mb_01 | 62 | `../assets/Figures/Kompression.gif` | fehlt |
| mb_wst/wst_mb_01 | 64 | `../assets/Figures/IWES_test.jpg` | fehlt |
| mb_wst/wst_mb_01 | 65 | `../assets/Figures/EF1.png` | fehlt |
| mb_wst/wst_mb_01 | 65 | `../assets/Figures/EF2.png` | fehlt |
| mb_wst/wst_mb_01 | 70 | `../assets/Figures/Spannung-Dehnung.png` | fehlt |
| mb_wst/wst_mb_01 | 70 | `../assets/Figures/Spannung-Dehnrate.png` | fehlt |
| mb_wst/wst_mb_01 | 71 | `../assets/Figures/Spannung-Zeit.png` | fehlt |
| mb_wst/wst_mb_01 | 71 | `../assets/Figures/Hysteresis.png` | fehlt |
| mb_wst/wst_mb_01 | 73 | `../assets/styles/vorlesung.png` | fehlt |
| mb_wst/wst_mb_01 | 74 | `../assets/Figures/Rock_salt_crystal.jpg` | fehlt |
| mb_wst/wst_mb_01 | 75 | `../assets/Figures/Einheitszelle.png` | fehlt |
| mb_wst/wst_mb_01 | 78 | `../assets/Figures/ideales_gitter.png` | fehlt |
| mb_wst/wst_mb_01 | 80 | `../assets/Figures/versetzung.png` | fehlt |
| mb_wst/wst_mb_01 | 80 | `https://upload.wikimedia.org/wikipedia/commons/7/77/Versetzung_im_2D-Kristall.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 81 | `https://www.struers.com/-/media/Struers-media-library/Knowledge/Materials/Grain-structures/FIg-0A-974x732-px.jpg?lm=20191009T054854Z&h=732&w=974&hash=4504C0AA9A9B6DEB6BDF91CC93EDF46ED9AADF75` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 82 | `../assets/Figures/fragezeichen.png` | fehlt |
| mb_wst/wst_mb_01 | 85 | `../assets/Figures/Beispiel_plast.bmp` | fehlt |
| mb_wst/wst_mb_01 | 88 | `https://upload.wikimedia.org/wikipedia/commons/6/64/Spgs-Dehnungs-Kurve_Dehngrenze.svg` | extern (nicht geprüft) |
| mb_wst/wst_mb_01 | 89 | `https://upload.wikimedia.org/wikipedia/commons/6/6e/Spgs-Dehnungs-Kurve_Streckgrenze.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 6 | `https://assets.weforum.org/editor/O0kfISVKT3B1KgiiJecM2jpNSGbWr4ZEFo8s4huwCFs.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 10 | `https://bahnblogstelle.com/wp-content/uploads/2026/06/2026-06-SN-Leipzig-Hitze-Sommer-Strassenbahn-Schaeden-Bitumen-verfluessigt__c__dpa-Heiko-Rebsch-1024x576.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 10 | `https://i0.gmx.net/image/280/32993280,pd=2/hitze-beschaedigt-betonplatten-autobahn-a10.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 26 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Gu%C3%9Fteil_2007.gif` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 26 | `https://upload.wikimedia.org/wikipedia/commons/2/2e/LPD_22_MAR_2010.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 27 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 28 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 28 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 28 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 29 | `https://upload.wikimedia.org/wikipedia/commons/c/ca/Langstab-Isolator_110_kV.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 30 | `https://upload.wikimedia.org/wikipedia/commons/1/15/Magnifying_Glass_Photo.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 53 | `https://upload.wikimedia.org/wikipedia/commons/6/65/Querkontraktion_am_einachsig_gezogenen_Stab.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_01 | 59 | `https://upload.wikimedia.org/wikipedia/commons/f/f3/Silly_putty_dripping.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 2 | `https://wiki.arnold-horsch.de/images/6/6e/Strukturebene_Metall-2.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 3 | `https://upload.wikimedia.org/wikipedia/commons/0/00/Periodensystem_Einfach.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 10 | `https://wisc.pb.unizin.org/app/uploads/sites/564/2020/06/Unit01Day06-H2MoleculeEvsBondLengthFinal.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 15 | `https://upload.wikimedia.org/wikipedia/commons/c/c5/NaCl-Obtenci%C3%B3n-2.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 18 | `https://upload.wikimedia.org/wikipedia/commons/d/d7/Calcium-fluoride-3D-ionic.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 38 | `https://upload.wikimedia.org/wikipedia/commons/4/41/Nuvola_di_elettroni.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 56 | `https://upload.wikimedia.org/wikipedia/commons/c/cf/Forze_di_London.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 63 | `https://upload.wikimedia.org/wikipedia/commons/1/1a/Acetic_Acid_Hydrogenbridge_V.2.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 68 | `https://upload.wikimedia.org/wikipedia/commons/1/19/Lego_bricks.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 69 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Bundesarchiv_Bild_183-P0619-306%2C_Trabant_601.jpg/640px-Bundesarchiv_Bild_183-P0619-306%2C_Trabant_601.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 70 | `https://upload.wikimedia.org/wikipedia/commons/5/5b/Graphene-graphite_relation.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_02 | 71 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Circular_HEPA_air_filter_%26_activated_carbon_filter_%281%29.jpg/640px-Circular_HEPA_air_filter_%26_activated_carbon_filter_%281%29.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 11 | `https://upload.wikimedia.org/wikipedia/commons/d/d5/Miller_Indices_Felix_Kling.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 13 | `https://www.edelmetallschmiede.ch/wp-content/uploads/2018/05/Gefuege1.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 14 | `https://www.edelmetallschmiede.ch/wp-content/uploads/2018/05/Gefuege1.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 20 | `https://upload.wikimedia.org/wikipedia/commons/f/fe/Spruce_plywood.JPG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 20 | `https://upload.wikimedia.org/wikipedia/commons/0/03/14-05-28-LEGO-by-RalfR-061.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 26 | `https://cdn1.slideserve.com/3117708/slide1-l.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 31 | `https://upload.wikimedia.org/wikipedia/commons/4/4b/Silica.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 37 | `https://upload.wikimedia.org/wikipedia/commons/2/22/Schema_-_n-dotiertes_Silicium.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 37 | `https://upload.wikimedia.org/wikipedia/commons/0/0d/Schema_-_p-dotiertes_Silicium.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 39 | `https://upload.wikimedia.org/wikipedia/commons/7/77/Versetzung_im_2D-Kristall.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 42 | `https://upload.wikimedia.org/wikipedia/commons/9/99/Dislocation_edge_d2.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 42 | `https://upload.wikimedia.org/wikipedia/commons/5/52/Dislocation_screw_e.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 48 | `https://www.struers.com/-/media/Struers-media-library/Knowledge/Materials/Grain-structures/FIg-0A-974x732-px.jpg?lm=20191009T054854Z&h=732&w=974&hash=4504C0AA9A9B6DEB6BDF91CC93EDF46ED9AADF75` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 62 | `https://upload.wikimedia.org/wikipedia/commons/6/64/Spgs-Dehnungs-Kurve_Dehngrenze.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 64 | `https://upload.wikimedia.org/wikipedia/commons/6/6e/Spgs-Dehnungs-Kurve_Streckgrenze.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 66 | `https://leichtbau.dlr.de/wp-content/uploads/2022/03/boom_blank_be.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 67 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 68 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_03 | 69 | `https://upload.wikimedia.org/wikipedia/commons/2/26/Kriechen-Werkstoffvorgaenge.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 11 | `https://upload.wikimedia.org/wikipedia/commons/a/a8/114_once_an_iceberg_now_a_Growler_and_a_scupture_V-P_%28cropped%29.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 18 | `https://upload.wikimedia.org/wikipedia/commons/5/58/Cementite.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 20 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 21 | `https://upload.wikimedia.org/wikipedia/commons/a/a7/Vanadium-bar.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 21 | `https://upload.wikimedia.org/wikipedia/commons/5/5e/AlubronzeCuAl20v500.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 22 | `https://upload.wikimedia.org/wikipedia/commons/a/a7/Gefuegebildung.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 35 | `https://tse1.mm.bing.net/th/id/OIP.tK_WZq_J28dNU-D5WwcJhwHaC8?pid=Api` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 35 | `https://s3.eu-central-1.amazonaws.com/weka-alps-media/media/factory/_1200x630_crop_center-center_82_none/4687.png?mtime=1640248699` | extern (nicht geprüft) |
| stream_material_science/stream_wst_04 | 43 | `https://wiki.arnold-horsch.de/images/a/a5/16MnCrS5-CRIDA_Gr%C3%BCn.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_05 | 9 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_05 | 43 | `https://www.giessereilexikon.com/uploads/tx_d3ency/687-02.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_05 | 44 | `https://upload.wikimedia.org/wikipedia/commons/b/b9/Peritektikum.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 14 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 15 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-legierungstypen-einteilung-loeslich-unloeslich.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 21 | `https://upload.wikimedia.org/wikipedia/commons/b/be/Ductility.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 22 | `https://upload.wikimedia.org/wikipedia/commons/b/be/Ductility.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 26 | `https://upload.wikimedia.org/wikipedia/commons/5/54/GraphitGitter4.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 32 | `https://upload.wikimedia.org/wikipedia/commons/a/ac/Primaerzementit.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 34 | `https://upload.wikimedia.org/wikipedia/de/c/c8/Perlit.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 35 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-eisen-kohlenstoff-diagramm-anteile-vollstaendig.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 42 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-eisen-kohlenstoff-diagramm-anteile-vollstaendig.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 47 | `https://upload.wikimedia.org/wikipedia/commons/f/fa/Steel_035_water_quenched.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 48 | `https://upload.wikimedia.org/wikipedia/commons/5/54/Bain%27sches_Modell_der_marten-sitischen_Umwandlung.gif` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 49 | `https://upload.wikimedia.org/wikipedia/commons/2/20/Martensit_-_Oberfl%C3%A4chenreliefbildung.gif` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 52 | `https://upload.wikimedia.org/wikipedia/commons/0/00/522OB80Si10_450.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 53 | `https://upload.wikimedia.org/wikipedia/commons/0/00/522OB80Si10_450.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 54 | `https://upload.wikimedia.org/wikipedia/commons/0/00/522OB80Si10_450.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 74 | `https://www.tec-science.com/wp-content/uploads/2021/02/de-eisen-kohlenstoff-diagramm-anteile-vollstaendig.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 77 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-druckversuch-druckspannung-stauchungs-diagramm.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 79 | `https://www.giessereilexikon.com/uploads/tx_d3ency/189-01.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 80 | `https://www.giessereilexikon.com/uploads/tx_d3ency/189-01.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 81 | `https://www.gsl-metallhandel.de/images/gusseisen-mit-lamellengraphit-maschinengeformt.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 83 | `https://matdania.com/wp-content/uploads/2017/04/Nodular_Iron.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_06 | 84 | `https://matdania.com/wp-content/uploads/2017/04/Nodular_Iron.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_07 | 70 | `https://upload.wikimedia.org/wikipedia/commons/4/42/Gears_large.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_07 | 73 | `http://wiki.arnold-horsch.de/images/3/36/Flamm-1.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_07 | 74 | `http://wiki.arnold-horsch.de/images/3/36/Flamm-1.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_07 | 75 | `http://wiki.arnold-horsch.de/images/c/c8/Induktion-1.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 4 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Sleeping_students.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 6 | `https://upload.wikimedia.org/wikipedia/commons/b/b2/Fatigue_Test_on_Fuselage_of_Comet_1_G-ALYU_%2827698073420%29.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 7 | `https://upload.wikimedia.org/wikipedia/commons/1/1e/Aloha_Airlines_Flight_243_fuselage.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 12 | `https://leichtbau.dlr.de/wp-content/uploads/2021/11/Abbildung-2_Innovationsbericht_Wasserstofftank_CG06.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 15 | `https://upload.wikimedia.org/wikipedia/commons/1/1c/Woehlerlinie.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 25 | `https://www.ing-hanke.de/wp-content/uploads/2022/05/Fatigue_Bereiche.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 27 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-erstellung.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 28 | `https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-spannungsverhaeltnis.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 29 | `https://www.ing-hanke.de/wp-content/uploads/2020/03/Dauerfestigkeitsschaulbild_Smith-Diagramm.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 31 | `https://upload.wikimedia.org/wikipedia/commons/9/96/Pedalarm_Bruch.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 31 | `https://farm6.staticflickr.com/5522/12140479094_6f746014ab_z.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 33 | `https://www.maschinenbau-wissen.de/bilder/skripte/mechanik/kerbspannung-01.PNG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 35 | `https://www.ing-hanke.de/wp-content/uploads/2020/03/Abminderungsfaktoren_Dauerfestigkeit_Rauheit_Sproedheit_Stahl.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 44 | `https://upload.wikimedia.org/wikipedia/commons/3/31/Rt%2BRv%2BRp.gif` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 46 | `https://encyclopedia.pub/media/item_content/202209/6333de2d03ef5energies-15-05672-g008.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 49 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 53 | `https://media.springernature.com/original/springer-static/image/chp:10.1007%2F978-3-658-17851-2_4/MediaObjects/299062_3_De_4_Fig17_HTML.gif` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 56 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig1_HTML.gif?as=webp` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 57 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig10_HTML.gif?as=webp` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 58 | `https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig10_HTML.gif?as=webp` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 61 | `https://upload.wikimedia.org/wikipedia/commons/b/bf/Cavitation.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 63 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 64 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 73 | `https://upload.wikimedia.org/wikipedia/commons/thumb/4/48/Question_mark_alternate.svg/1200px-Question_mark_alternate.svg.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_08 | 73 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Smith2.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 1 | `https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 7 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Ratte-Vache.jpeg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 8 | `https://upload.wikimedia.org/wikipedia/commons/c/cb/Paramecium.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 9 | `https://espirituracer.com/archivos/2018/06/crash-test-volvo-855x463.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 16 | `https://upload.wikimedia.org/wikipedia/commons/0/0c/Inspekt_desk_50kN_IMGP8563.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 16 | `https://upload.wikimedia.org/wikipedia/commons/6/6f/Al_tensile_test.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 18 | `https://www.zwickroell.com/fileadmin/_processed_/2/7/csm_ASTME8_Probenkoerper_mit_Massen_a69594facc.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 18 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Cruciform.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 18 | `https://upload.wikimedia.org/wikipedia/commons/3/30/Pruefstaebchen.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 22 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/28/Deroulement_rupture_ductile.svg/1920px-Deroulement_rupture_ductile.svg.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 38 | `https://wiki.polymerservice-merseburg.de/images/thumb/d/df/Rissoeffnungsmoden.jpg/600px-Rissoeffnungsmoden.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 63 | `https://sentin.ai/wp-content/uploads/2020/08/POD-Curve-768x768.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 64 | `https://upload.wikimedia.org/wikipedia/commons/4/44/Kohlenstofffasermatte.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 68 | `https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Ressuage_principe_2.svg/330px-Ressuage_principe_2.svg.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 72 | `https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig1/AS:297342013067264@1447903268377/Plate-and-actuator_W640.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 72 | `https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig3/AS:297342013067266@1447903268956/The-continues-debonding-region-A-shown-by-C-T-images-in-several-frames-see-Fig-2_W640.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 77 | `https://www.researchgate.net/profile/Andrzej-Rysak/publication/291827506/figure/fig4/AS:322054793515011@1453795254691/Modal-analysis-of-the-vibrating-beam-in-the-fixed-mass-case-The-corresponding-bending_W640.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 77 | `https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Modal_testing-detail.tif/lossy-page1-489px-Modal_testing-detail.tif.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 79 | `https://upload.wikimedia.org/wikipedia/commons/0/07/Overview_Seismic_Waves.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 81 | `https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 82 | `https://upload.wikimedia.org/wikipedia/commons/b/bd/Wave_group.gif` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 89 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/UT_principe.svg/660px-UT_principe.svg.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 90 | `https://upload.wikimedia.org/wikipedia/commons/0/08/Swing_shaft_spline_cracking.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 92 | `https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-2-DE.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 93 | `https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-1-DE.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 95 | `https://wiki.polymerservice-merseburg.de/images/4/40/A_bild.JPG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 96 | `https://www.spektrum.de/lexika/images/physik/fff925_w.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 97 | `https://upload.wikimedia.org/wikipedia/de/1/1f/C-bild-2.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 98 | `https://wiki.polymerservice-merseburg.de/images/a/a7/D_Bild_Technik-4.JPG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 98 | `https://wiki.polymerservice-merseburg.de/images/a/af/D_Bild_Technik-1.JPG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 99 | `https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 107 | `https://www.geosig.com/images/page_image_111.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig5.jpeg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig4.jpeg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 109 | `https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig2.jpeg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 110 | `https://onlinelibrary.wiley.com/cms/asset/7f3901c5-5735-4b5f-8ce1-655b4e3fcfe7/mfig001.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 112 | `https://www.researchgate.net/profile/Joseph-Morlier/publication/233854676/figure/fig3/AS:339754907389955@1458015290184/Modal-Assurance-Criteria-MAC-of-modeshapes-of-undamaged-plate-Vs-damaged-plate-gives-no_W640.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 113 | `https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 117 | `https://www.ikts.fraunhofer.de/de/abteilungen/werkstoff_prozesscharakterisierung/korrelative_mikroskopie_und_materialdaten/fa_multiskalige-3D-analytik_datenkorrelation_und_praeparation_in_der_halbleiterentwicklung/jcr:content/contentPar/sectioncomponent_cop/sectionParsys/imagerow/imageComponent1/image.img.4col.jpg/1683533051397/39-4-3d-detailansicht-eines-cpu-chips.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 118 | `https://static1.olympus-ims.com/data/Image/appnotes/GrainSizeAnalysis_AppNote_img4_rev.jpg?rev=9463` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 119 | `https://upload.wikimedia.org/wikipedia/commons/e/ef/Funktionsprinzip_REM.gif` | extern (nicht geprüft) |
| stream_material_science/stream_wst_09 | 120 | `https://upload.wikimedia.org/wikipedia/commons/0/0f/AFM_%28used%29_cantilever_in_Scanning_Electron_Microscope%2C_magnification_1000x.GIF` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 2 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 15 | `https://kluthe.com/magazin/wp-content/uploads/2023/02/Galvanisierung-850x448.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 28 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 29 | `https://upload.wikimedia.org/wikipedia/commons/8/84/Pitting_corrosion-scheme.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 29 | `https://upload.wikimedia.org/wikipedia/commons/b/b3/Corrosion.Pit.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 30 | `https://upload.wikimedia.org/wikipedia/commons/5/55/Crevice-corrosion_scheme.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 30 | `https://upload.wikimedia.org/wikipedia/commons/9/9d/Crevice_corrosion_of_316_stainless_steel_in_desalination.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 31 | `https://upload.wikimedia.org/wikipedia/commons/7/7e/Galvanic-corrosion_scheme.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 31 | `https://upload.wikimedia.org/wikipedia/commons/0/08/Galvanic_corrosion_of_aluminum_and_steel_in_seawater.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 32 | `https://upload.wikimedia.org/wikipedia/commons/2/28/Intergranular_corrosion.JPG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 32 | `https://upload.wikimedia.org/wikipedia/commons/b/b4/Corrosi%C3%B3n_por_exfoliaci%C3%B3n_en_aluminio_-_01.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 33 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Stress_corrosion_cracking_revealed_by_magnetic_particles.JPG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 33 | `https://upload.wikimedia.org/wikipedia/commons/7/72/Stress-Corrosion-Cracking-caused-by-weld-stress-01.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 35 | `https://upload.wikimedia.org/wikipedia/commons/e/e0/Pfropfenentzinkung.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 36 | `https://upload.wikimedia.org/wikipedia/commons/4/46/ErosionCorrosion.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_10 | 36 | `https://upload.wikimedia.org/wikipedia/commons/0/0c/Filiform_corrosion_on_painted_aluminum.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 6 | `https://upload.wikimedia.org/wikipedia/commons/5/5d/Aluminium-4.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 8 | `https://www.chalcoaluminum.com/upload/image/20230316145542_41805.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 9 | `https://www.maschinenbau-wissen.de/bilder/skripte/werkstofftechnik/aluminium-herstellung-05.PNG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 11 | `https://images-of-elements.com/copper.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 14 | `https://images-of-elements.com/magnesium.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 14 | `https://images-of-elements.com/titanium-crystal.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 14 | `https://images-of-elements.com/nickel.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 15 | `https://images-of-elements.com/zinc.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 15 | `https://images-of-elements.com/lead.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 16 | `https://images-of-elements.com/tungsten-rod.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 21 | `https://upload.wikimedia.org/wikipedia/commons/2/27/Polymerstruktur-teilkristallin.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 22 | `https://upload.wikimedia.org/wikipedia/commons/0/02/Polymerstruktur-engmaschig_vernetzt.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 23 | `https://upload.wikimedia.org/wikipedia/commons/b/b7/Polymerstruktur-weitmaschig_vernetzt.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 29 | `https://upload.wikimedia.org/wikipedia/commons/a/a0/Polykondensation_Bakelit_1.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 33 | `https://upload.wikimedia.org/wikipedia/commons/7/71/Polymer_picture.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 37 | `https://upload.wikimedia.org/wikipedia/commons/6/62/Kalk-Natron-Glas_2D.svg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 46 | `https://upload.wikimedia.org/wikipedia/commons/a/ab/Pentamode.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 55 | `https://upload.wikimedia.org/wikipedia/commons/8/86/Furniererzeugung.png` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 56 | `https://upload.wikimedia.org/wikipedia/commons/0/09/Particle_board_close_up-vertical-f22_PNr%C2%B00100.jpg` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 57 | `https://upload.wikimedia.org/wikipedia/commons/f/fe/Spruce_plywood.JPG` | extern (nicht geprüft) |
| stream_material_science/stream_wst_11 | 58 | `https://upload.wikimedia.org/wikipedia/commons/7/74/STEICO_flex_Natural_Wood_Fibre_Insulation.jpg` | extern (nicht geprüft) |
| stream_mech_01 | 1 | `https://upload.wikimedia.org/wikipedia/commons/1/1d/KragbalkenA.png` | extern (nicht geprüft) |
| stream_mech_01 | 6 | `https://upload.wikimedia.org/wikipedia/commons/c/cd/Elmer-pump-heatequation.png` | extern (nicht geprüft) |
| stream_mech_01 | 7 | `https://biomec.upc.edu/wp-content/uploads/2016/09/biomechanics-multibody-600.png` | extern (nicht geprüft) |
| stream_mech_01 | 8 | `https://leichtbau.dlr.de/wp-content/uploads/2021/03/wind-scaled-1000x423.bmp` | extern (nicht geprüft) |
| wst_mb_13 | 1 | `https://upload.wikimedia.org/wikipedia/commons/a/a2/Bochumer_Verein-23-50078.jpg` | extern (nicht geprüft) |
| wst_mb_13 | 17 | `https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/McCree-Kurve_Keramik-Metallhalogenid-Lampe_DE.svg/1920px-McCree-Kurve_Keramik-Metallhalogenid-Lampe_DE.svg.png` | extern (nicht geprüft) |
| wst_mb_13 | 22 | `https://upload.wikimedia.org/wikipedia/commons/1/13/Dipole_im_elektrischen_Feld.svg` | extern (nicht geprüft) |
| wst_mb_13 | 25 | `https://upload.wikimedia.org/wikipedia/commons/9/92/Verschiedene_Kondensatoren_2.JPG` | extern (nicht geprüft) |
| wst_mb_13 | 32 | `https://www.halbleiter.org/images/fundamentals/doping/n-dotieren.gif` | extern (nicht geprüft) |
| wst_mb_13 | 32 | `https://www.halbleiter.org/images/fundamentals/doping/p-dotieren.gif` | extern (nicht geprüft) |
| wst_mb_13 | 34 | `https://upload.wikimedia.org/wikipedia/commons/0/0d/Paramagnetism_with_and_without_field.svg` | extern (nicht geprüft) |
| wst_mb_13 | 35 | `https://upload.wikimedia.org/wikipedia/commons/0/0a/Growing-magnetic-domains.svg` | extern (nicht geprüft) |
| wst_mb_13 | 36 | `https://upload.wikimedia.org/wikipedia/commons/b/bc/Ferrimagnetic_ordering_illustration.svg` | extern (nicht geprüft) |
| wst_mb_13 | 37 | `https://upload.wikimedia.org/wikipedia/commons/2/29/AntiferromagnetischerWerkstoff.png` | extern (nicht geprüft) |
