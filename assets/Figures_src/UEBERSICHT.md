# TikZ-Quellen neu gezeichneter Bilder

Stand 2026-12-16 (freigegeben und an die Zielpfade kopiert). Alle Bilder sind als TikZ/pgfplots neu gezeichnet (Quellen in `src/`, Bau mit `./build.sh`, 300 dpi).

Die PNGs wurden unter **gleichem Dateinamen** an die Zielpfade kopiert. Nach Änderung einer Quelle: neu bauen und wieder dorthin kopieren.
Bei abweichendem Seitenverhältnis ggf. die Breite auf der Folie prüfen.

| Bild | alt (px) | neu (px) | Zielpfad(e) | Folien | Hinweis |
|---|---|---|---|---|---|
| `Abb1.1s` | 363×196 | 940×607 | `Werkstofftechnik_2/wst2_mb_v13_zfp/assets/Abb1.1s.png` | wst2_mb_v13_zfp |  |
| `Faserkerben` | 794×202 | 2008×440 | `assets/Figures/FKV/Faserkerben.png` | FF_strength, composites_02, composites_v02_fasern, wst2_mb_v02_festigkeit_plastizitaet | Quelle wie bisher auf der Folie angeben |
| `Kokille` | 366×280 | 1029×815 | `assets/Figures/Kokille.png` | mti_ft_03, mti_ft_06, stream_wst_04, wst_mb_04 | Kornform zufällig erzeugt (fester Seed) |
| `Konstituionelle_abkuehlung` | 343×242 | 1265×1001 | `assets/Figures/Konstituionelle_abkuehlung.png` | mti_ft_06, stream_wst_05, wst_mb_05 | Konoden physikalisch korrekt (c_S auf Liquidus bei T3, c_α auf Solidus bei T2) – weicht leicht von der alten Zeichnung ab |
| `Korngrenzenaetzung` | 275×249 | 1405×733 | `assets/Figures/Korngrenzenaetzung.png` | mti_ft_06, stream_wst_04, wst_mb_04 | Seitenverhältnis 1,9 statt 1,1 (breiter) |
| `OrientierungCFaser` | 695×378 | 1627×888 | `assets/Figures/FKV/OrientierungCFaser.png` | composites_02, composites_v02_fasern, wst2_mb_v11_faserverbund | Messpunkte aus dem Original abgelesen, Ausgleichskurve 100+1176·e^(−0,3x) |
| `Zustandsdiagramm_Eisen_Blei` | 343×242 | 1267×1001 | `assets/Figures/Zustandsdiagramm_Eisen_Blei.png` | mti_ft_06, stream_wst_05, wst_mb_05 |  |
| `Zustandsdiagramm_Kupfer_Nickel` | 343×242 | 1265×1001 | `assets/Figures/Zustandsdiagramm_Kupfer_Nickel.png` | mti_ft_06, stream_wst_05, wst_mb_05 |  |
| `biegelinie_element` | 312×199 | 1182×528 | `Berufungsvorlesung/biegelinie_2ordnung/assets/biegelinie_element.png`<br>`Berufungsvorlesung/gesamtvortrag/assets/biegelinie_element.png` | biegelinie_2ordnung, gesamtvortrag |  |
| `bondbased` | 378×76 | 1142×233 | `assets/Figures/bondbased.png` | FF_PD, FF_numerics_PD, gju_research, pd_01 | Beschriftung F12=f, F21=f wie im Original belassen |
| `federmodell` | 306×293 | 615×569 | `assets/Figures/wst/federmodell.png` | FF_bonds, wst2_mb_v01_bindungen |  |
| `festigkeitssteigerung_schneiden` | 502×275 | 1282×730 | `FractureFatigue/FF_strength/assets/festigkeitssteigerung_schneiden.png`<br>`Werkstofftechnik_2/wst2_mb_v02_festigkeit_plastizitaet/assets/festigkeitssteigerung_schneiden.png` | FF_strength, wst2_mb_v02_festigkeit_plastizitaet |  |
| `honeycomb` | 282×408 | 805×882 | `assets/Figures/honeycomb.png` | Berufsschule, GJU_mat_introduction, mti_ft_13, mti_ft_16, wst_mb_11, wst_mb_12 | Quelle (CC BY-SA 2.5) nicht mehr im Bild – auf der Folie als „nach: Wikimedia Commons, CC BY-SA 2.5“ angeben; Seitenverhältnis 0,91 statt 0,69 |
| `ideales_gitter` | 125×125 | 591×591 | `assets/Figures/ideales_gitter.png` | material_science_de_lecture_01, mti_ft_04, stream_wst_03, wst_mb_01, wst_mb_03 |  |
| `ingenieurdehnung_vs_wahre_dehnung` | 600×400 | 1496×1054 | `Werkstofftechnik_2/wst2_mb_s03_spannungen_dehnungen/assets/ingenieurdehnung_vs_wahre_dehnung.png`<br>`Werkstofftechnik_2/wst2_mb_v03_spannungen_dehnungen/assets/ingenieurdehnung_vs_wahre_dehnung.png` | wst2_mb_v03_spannungen_dehnungen |  |
| `kosten` | 650×577 | 1708×1522 | `assets/Figures/kosten.png` | wst2_mb_v14_wiederholung | €/kg-Bereiche aus dem unscharfen Original abgelesen (ungefähr) |
| `luedersband` | 369×259 | 1100×805 | `FractureFatigue/FF_strength/assets/luedersband.png`<br>`Werkstofftechnik_2/wst2_mb_v02_festigkeit_plastizitaet/assets/luedersband.png` | FF_strength, wst2_mb_v02_festigkeit_plastizitaet |  |
| `model_comp` | 1239×585 | 1558×732 | `Berufungsvorlesung/forschungsstrategie/assets/model_comp.png`<br>`Berufungsvorlesung/gesamtvortrag/assets/model_comp.png`<br>`assets/Figures/model_comp.png` | FF_PD, FF_numerics_PD, gju_research, pd_01 | Beschriftung englisch wie das Original |
| `nosb` | 378×101 | 1142×310 | `assets/Figures/nosb.png` | FF_PD, FF_numerics_PD, gju_research, pd_01 |  |
| `osb` | 378×75 | 1142×239 | `assets/Figures/osb.png` | FF_PD, FF_numerics_PD, gju_research, pd_01 |  |
| `schrumpfrisse` | 351×261 | 1026×828 | `assets/Figures/FKV/schrumpfrisse.png` | composites_v03_matrix, wst2_mb_v11_faserverbund |  |
| `spezifische_Eigenschaften` | 1715×847 | 2036×1159 | `assets/Figures/spezifische_Eigenschaften.png` | Berufsschule, GJU_mat_introduction, material_science_de_lecture_05, mti_ft_13, mti_ft_16, stream_wst_11, wst_mb_11, wst_mb_12 | Punkte abgelesen; Beschriftungen auf Deutsch (Stahl statt Steel, Kurzfaser statt Short Fiber); Seitenverhältnis 1,76 statt 2,0 |
| `versetzung` | 151×125 | 709×591 | `assets/Figures/versetzung.png` | material_science_de_lecture_01, mti_ft_04, stream_wst_03, wst_mb_01, wst_mb_03 |  |

## Nicht neu gezeichnet

- Fotos (`zugpruefmaschine.png`, `Abb3.7s.png` u. a. aus der Liste in `Bildaufloesung.md`): brauchen bessere Originale, nicht hochskalieren.
- Gefügebilder (Kategorie „prüfen“): sind Aufnahmen, keine Skizzen.
