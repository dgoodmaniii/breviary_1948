# Breviarium Romanum (Desclée, Tournai): Markdown transcription

A transcription, read by eye from the scans `brev_V-N.pdf` (V = volume, N = part), of the four-volume *Breviarium Romanum* (Pars Hiemalis, Verna, Æstiva, Autumnalis). The OCR layer is used only to find pages and to flag places to read again.

## LaTeX edition

The PDFs are in `pdf/`: one for each volume, and `breviarium-0-praeliminaria.pdf`, which holds the front matter of volume 1 and, once only, the offices and prayers printed at the end of all four (the Little Office with the parts proper to each season); the grace at meals and the Itinerarium stay in every volume. Keep the five in the same folder: their links go from one to another, and a page in another volume is given with its name (Præl., Hiem., Vern., Æst., Aut.). Outside the Psalter, a psalm that stands there word for word is given by its opening words and page. Each volume ends with an index of the psalms by their opening words. The Markdown keeps the arrangement of the printed book.

The sources of the PDFs are in `latex/`: `latex/<volume>/*.tex` are written from `src/` by `python3 tools/latex.py` (do not edit them), and all the typography is in `latex/breviarium.sty`, where every kind of heading is an instance of LaTeX's `heading` template (`\DeclareInstance`, `\EditInstance`). `latex/make.sh` typesets them (LuaLaTeX, TeX Live 2026 or later; Symbola, for the crosses, is in `latex/fonts/`). Red crosses show where one signs oneself (☩ the whole body, ✠ the lips, ☨ the heart); the printed books have none in these places. ☩ also stands for the crosses they print in blessings. Page numbers in cross-references are those of the new setting.

## State of the work

| Volume | Section | Printed pages | State |
|---|---|---|---|
| 1 Hiemalis | [Approbation; Bulls « Quod a nobis » and « Divino afflatu »](text/1-hiemalis/00a-approbatio-et-bullae.md) | ij–x | done |
| 1 Hiemalis | [De anno et ejus partibus; Paschal tables; movable feasts 2027–2057](text/1-hiemalis/00b-de-anno-et-ejus-partibus.md) | x–xxiij (xij–xiij missing from the scan, supplied) | done |
| 1 Hiemalis | [Kalendarium](text/1-hiemalis/00c-kalendarium.md) | xxiv–xxxv | done |
| 1 Hiemalis | [Rubricæ generales Breviarii](text/1-hiemalis/00d-rubricae-generales.md) | xxxvj–lxxj | done |
| 1 Hiemalis | [Additiones et Variationes in Rubricis Breviarii](text/1-hiemalis/00e-additiones-et-variationes.md) | lxxij–lxxxj | done |
| 1 Hiemalis | [Duæ Tabellæ; Notanda in præcedentes Tabellas](text/1-hiemalis/00f-tabellae.md) | lxxxij–xcij | done |
| 1 Hiemalis | [Ordinarium divini Officii](text/1-hiemalis/01-ordinarium.md) | 1–35 | done |
| 1 Hiemalis | [Psalterium: Dominica](text/1-hiemalis/02-psalterium-dominica.md) | 36–78 | done |
| 1 Hiemalis | [Psalterium: Feria secunda](text/1-hiemalis/03-psalterium-feria-ii.md) | 78–117 | done |
| 1 Hiemalis | [Psalterium: Feria tertia](text/1-hiemalis/04-psalterium-feria-iii.md) | 117–155 | done |
| 1 Hiemalis | [Psalterium: Feria quarta](text/1-hiemalis/05-psalterium-feria-iv.md) | 155–196 | done |
| 1 Hiemalis | [Psalterium: Feria quinta](text/1-hiemalis/06-psalterium-feria-v.md) | 196–235 | done |
| 1 Hiemalis | [Psalterium: Feria sexta](text/1-hiemalis/07-psalterium-feria-vi.md) | 236–277 | done |
| 1 Hiemalis | [Psalterium: Sabbato](text/1-hiemalis/08-psalterium-sabbato.md) | 278–318 | done |
| 1 Hiemalis | [Proprium de Tempore: Advent, week I](text/1-hiemalis/09-adventus-hebdomada-i.md) | 319–335 | done |
| 1 Hiemalis | [Proprium de Tempore: Advent, week II](text/1-hiemalis/10-adventus-hebdomada-ii.md) | 335–349 | done |
| 1 Hiemalis | [Proprium de Tempore: Advent, week III, with the great O antiphons and Ember days](text/1-hiemalis/11-adventus-hebdomada-iii.md) | 349–368 | done |
| 1 Hiemalis | [Proprium de Tempore: Advent, week IV](text/1-hiemalis/12-adventus-hebdomada-iv.md) | 369–381 | done |
| 1 Hiemalis | [Proprium de Tempore: Vigil and Nativity of the Lord](text/1-hiemalis/13-nativitas-domini.md) | 381–405 | done |
| 1 Hiemalis | [Proprium de Tempore: St Stephen, St John, Holy Innocents](text/1-hiemalis/14-stephanus-joannes-innocentes.md) | 406–426 | done |
| 1 Hiemalis | [Proprium de Tempore: Sunday within the Octave, St Thomas, sixth day, St Silvester](text/1-hiemalis/15-infra-octavam-nativitatis.md) | 426–446 | done |
| 1 Hiemalis | [Proprium de Tempore: Circumcision of the Lord](text/1-hiemalis/16-in-circumcisione-domini.md) | 446–460 | done |
| 1 Hiemalis | [Proprium de Tempore: Most Holy Name of Jesus](text/1-hiemalis/17-sanctissimi-nominis-jesu.md) | 460–475 | done |
| 1 Hiemalis | [Proprium de Tempore: 2–5 January, Octave days and Vigil of the Epiphany](text/1-hiemalis/18-a-die-2-ad-5-januarii.md) | 475–491 | done |
| 1 Hiemalis | [Proprium de Tempore: Epiphany](text/1-hiemalis/19-in-epiphania-domini.md) | 492–511 | done |
| 1 Hiemalis | [Proprium de Tempore: Holy Family, Sunday within the Octave of the Epiphany](text/1-hiemalis/20-sanctae-familiae.md) | 511–528 | done |
| 1 Hiemalis | [Proprium de Tempore: 7–13 January, within and on the Octave day of the Epiphany](text/1-hiemalis/21-infra-octavam-epiphaniae.md) | 528–553 | done |
| 1 Hiemalis | [Proprium de Tempore: Sunday I after the Epiphany and its week](text/1-hiemalis/22-hebdomada-i-post-epiphaniam.md) | 553–565 | done |
| 1 Hiemalis | [Proprium de Tempore: Sunday II after the Epiphany and its week](text/1-hiemalis/23-hebdomada-ii-post-epiphaniam.md) | 566–577 | done |
| 1 Hiemalis | [Proprium de Tempore: Sunday III after the Epiphany and its week](text/1-hiemalis/24-hebdomada-iii-post-epiphaniam.md) | 577–587 | done |
| 1 Hiemalis | [Proprium de Tempore: Sunday IV after the Epiphany and its week](text/1-hiemalis/25-hebdomada-iv-post-epiphaniam.md) | 587–598 | done |
| 1 Hiemalis | [Proprium de Tempore: Sunday V after the Epiphany and its week](text/1-hiemalis/26-hebdomada-v-post-epiphaniam.md) | 598–609 | done |
| 1 Hiemalis | [Proprium de Tempore: Sunday VI after the Epiphany and its week](text/1-hiemalis/27-hebdomada-vi-post-epiphaniam.md) | 609–619 | done |
| 1 Hiemalis | [Proprium de Tempore: Septuagesima Sunday and its week](text/1-hiemalis/28-hebdomada-septuagesimae.md) | 619–636 | done |
| 1 Hiemalis | [Proprium de Tempore: Sexagesima Sunday and its week](text/1-hiemalis/29-hebdomada-sexagesimae.md) | 636–651 | done |
| 1 Hiemalis | [Proprium de Tempore: Quinquagesima Sunday, Ash Wednesday and the days after](text/1-hiemalis/30-hebdomada-quinquagesimae.md) | 651–668 | done |
| 1 Hiemalis | [Proprium Sanctorum: Rubrics, and the feasts of November (S. Silvester, S. Saturninus, S. Andrew)](text/1-hiemalis/31-festa-novembris.md) | 669–684 | done |
| 1 Hiemalis | [Proprium Sanctorum: 2–7 December (S. Bibiana, S. Francis Xavier, S. Peter Chrysologus, S. Sabbas, S. Nicholas, S. Ambrose)](text/1-hiemalis/32-festa-decembris-i.md) | 684–700 | done |
| 1 Hiemalis | [Proprium Sanctorum: The Immaculate Conception (8 December)](text/1-hiemalis/33-in-conceptione-immaculata.md) | 701–716 | done |
| 1 Hiemalis | [Proprium Sanctorum: Within the Octave of the Immaculate Conception (9–12 December); St Damasus](text/1-hiemalis/34-infra-octavam-conceptionis-i.md) | 716–731 | done |
| 1 Hiemalis | [Proprium Sanctorum: St Lucy, Octave of the Immaculate Conception, St Eusebius, St Thomas (13–21 December)](text/1-hiemalis/35-festa-decembris-ii.md) | 731–752 | done |
| 1 Hiemalis | [Proprium Sanctorum: Festa Januarii, 14–19 Jan. (S. Hilarii – Ss. Marii et Soc.)](text/1-hiemalis/36-festa-januarii-i.md) | 752–773 | done |
| 1 Hiemalis | [Proprium Sanctorum: Festa Januarii, 20–24 Jan. (Ss. Fabiani et Sebastiani – S. Timothei)](text/1-hiemalis/37-festa-januarii-ii.md) | 773–798 | done |
| 1 Hiemalis | [Proprium Sanctorum: Festa Januarii, 25–31 Jan. (In Conversione S. Pauli – S. Joannis Bosco)](text/1-hiemalis/38-festa-januarii-iii.md) | 798–834 | done |
| 1 Hiemalis | [Proprium Sanctorum: Festa Februarii, 1–4 Feb. (S. Ignatii – S. Andreæ Corsini)](text/1-hiemalis/39-festa-februarii-i.md) | 834–849 | done |
| 1 Hiemalis | [Proprium Sanctorum: Festa Februarii, 5–10 Feb. (S. Agathæ – S. Scholasticæ)](text/1-hiemalis/40-festa-februarii-ii.md) | 849–879 | done |
| 1 Hiemalis | [Proprium Sanctorum: Festa Februarii, 11–18 Feb. (In Apparitione B. M. V. Immaculatæ – S. Simeonis)](text/1-hiemalis/41-festa-februarii-iii.md) | 879–903 | done |
| 1 Hiemalis | [Proprium Sanctorum: Festa Februarii, 22–28 Feb. (In Cathedra S. Petri Antiochiæ – S. Gabrielis a Virgine Perdolente)](text/1-hiemalis/42-festa-februarii-iv.md) | 903–922 | done |
| 1 Hiemalis | [Proprium Sanctorum: Festa Martii, 4–12 Mart. (S. Casimiri – S. Gregorii I)](text/1-hiemalis/43-festa-martii.md) | 922–944 | done |
| 1 Hiemalis | [Commune Sanctorum: In Vigiliis Apostolorum, Commune Apostolorum et Evangelistarum](text/1-hiemalis/44-commune-apostolorum.md) | [1]–[28] | done |
| 1 Hiemalis | [Commune Sanctorum: Summorum Pontificum, unius Martyris](text/1-hiemalis/45-commune-unius-martyris.md) | [28¹]–[48] | done |
| 1 Hiemalis | [Commune Sanctorum: plurimorum Martyrum](text/1-hiemalis/46-commune-plurimorum-martyrum.md) | [49]–[68] | done |
| 1 Hiemalis | [Commune Sanctorum: Confessoris Pontificis, Doctorum](text/1-hiemalis/47-commune-confessoris-pontificis.md) | [69]–[93] | done |
| 1 Hiemalis | [Commune Sanctorum: Confessoris non Pontificis, Abbatum](text/1-hiemalis/48-commune-confessoris-non-pontificis.md) | [94]–[111] | done |
| 1 Hiemalis | [Commune Sanctorum: Virginum](text/1-hiemalis/49-commune-virginum.md) | [111]–[130] | done |
| 1 Hiemalis | [Commune Sanctorum: non Virginum](text/1-hiemalis/50-commune-non-virginum.md) | [130]–[140] | done |
| 1 Hiemalis | [Commune Sanctorum: Dedicationis Ecclesiæ](text/1-hiemalis/51-commune-dedicationis-ecclesiae.md) | [140]–[173] | done |
| 1 Hiemalis | [Commune Sanctorum: Festorum B. Mariæ Virginis](text/1-hiemalis/52-commune-festorum-b-mariae-virginis.md) | [174]–[189] | done |
| 1 Hiemalis | [Commune Sanctorum: Officium S. Mariæ in Sabbato](text/1-hiemalis/53-officium-s-mariae-in-sabbato.md) | [189]–[195] | done |
| 1 Hiemalis | [Commune Sanctorum: Officium Parvum B. Mariæ Virginis](text/1-hiemalis/54-officium-parvum-b-mariae-virginis.md) | [195]–[206] | done |
| 1 Hiemalis | [Officium Defunctorum](text/1-hiemalis/55-officium-defunctorum.md) | [207]–[231] | done |
| 1 Hiemalis | [Psalmi Graduales](text/1-hiemalis/56-psalmi-graduales.md) | [232]–[233] | done |
| 1 Hiemalis | [Septem Psalmi Pænitentiales cum Litaniis](text/1-hiemalis/57-septem-psalmi-paenitentiales.md) | [233]–[244] | done |
| 1 Hiemalis | [Ordo Commendationis animæ](text/1-hiemalis/58-ordo-commendationis-animae.md) | [244]–[251] | done |
| 1 Hiemalis | [Benedictio mensæ](text/1-hiemalis/59-benedictio-mensae.md) | [252]–[254] | done |
| 1 Hiemalis | [Itinerarium](text/1-hiemalis/60-itinerarium.md) | [254]–[255] | done |
| 1 Hiemalis | [Appendix: In Translatione almæ Domus B. M. V.](text/1-hiemalis/61-appendix-translatio-almae-domus.md) | [256]–[265] | done |
| 1 Hiemalis | [Preces ante et post Missam](text/1-hiemalis/62-preces-ante-et-post-missam.md) | [266]–[284] | done |
| 1 Hiemalis | [Litaniæ; Consecratio Sacratissimo Cordi Jesu](text/1-hiemalis/63-litaniae-et-consecratio-ss-cordi-jesu.md) | [285]–[291] | done |
| 1 Hiemalis | [Benedictiones variæ; Formulæ brevissimæ](text/1-hiemalis/64-benedictiones-variae-et-formulae-brevissimae.md) | [291]–[295] | done |
| 2 Verna | [Ordinarium divini Officii](text/2-verna/01-ordinarium.md) | 1–40 | done |
| 2 Verna | [Psalterium: Dominica](text/2-verna/02-psalterium-dominica.md) | 41–80 | done |
| 2 Verna | [Psalterium: Feria II](text/2-verna/03-psalterium-feria-ii.md) | 80–123 | done |
| 2 Verna | [Psalterium: Feria III](text/2-verna/04-psalterium-feria-iii.md) | 123–165 | done |
| 2 Verna | [Psalterium: Feria IV](text/2-verna/05-psalterium-feria-iv.md) | 166–210 | done |
| 2 Verna | [Psalterium: Feria V](text/2-verna/06-psalterium-feria-v.md) | 211–253 | done |
| 2 Verna | [Psalterium: Feria VI](text/2-verna/07-psalterium-feria-vi.md) | 253–295 | done |
| 2 Verna | [Psalterium: Sabbato](text/2-verna/08-psalterium-sabbato.md) | 296–338 | done |
| 2 Verna | [Hebdomada I in Quadragesima](text/2-verna/09-quadragesimae-hebdomada-i.md) | 339–360 | done |
| 2 Verna | [Hebdomada II in Quadragesima](text/2-verna/10-quadragesimae-hebdomada-ii.md) | 360–378 | done |
| 2 Verna | [Hebdomada III in Quadragesima](text/2-verna/11-quadragesimae-hebdomada-iii.md) | 378–398 | done |
| 2 Verna | [Hebdomada IV in Quadragesima](text/2-verna/12-quadragesimae-hebdomada-iv.md) | 398–416 | done |
| 2 Verna | [Hebdomada Passionis](text/2-verna/13-hebdomada-passionis.md) | 417–435 | done |
| 2 Verna | [Hebdomada major: Dominica in Palmis ad Feriam IV](text/2-verna/14-hebdomada-major.md) | 436–449 | done |
| 2 Verna | [Feria V in Cœna Domini](text/2-verna/15-feria-v-in-coena-domini.md) | 450–470 | done |
| 2 Verna | [Feria VI in Parasceve](text/2-verna/16-feria-vi-in-parasceve.md) | 471–485 | done |
| 2 Verna | [Sabbato sancto](text/2-verna/17-sabbato-sancto.md) | 486–499 | done |
| 2 Verna | [Dominica Resurrectionis et Octava Paschæ](text/2-verna/18-dominica-resurrectionis.md) | 500–522 | done |
| 2 Verna | [Dominica in Albis et hebdomada I post Octavam Paschæ](text/2-verna/19-dominica-in-albis.md) | 522–540 | done |
| 2 Verna | [Dominica II post Pascha et hebdomada II post Octavam Paschæ](text/2-verna/20-dominica-ii-post-pascha.md) | 540–557 | done |
| 2 Verna | [Dominica III post Pascha et hebdomada III post Octavam Paschæ](text/2-verna/21-dominica-iii-post-pascha.md) | 557–573 | done |
| 2 Verna | [Dominica IV post Pascha et hebdomada IV post Octavam Paschæ](text/2-verna/22-dominica-iv-post-pascha.md) | 574–588 | done |
| 2 Verna | [Dominica V post Pascha et Rogationes](text/2-verna/23-dominica-v-post-pascha.md) | 588–599 | done |
| 2 Verna | [In Ascensione Domini cum Feria VI et Sabbato infra Octavam](text/2-verna/24-in-ascensione-domini.md) | 600–622 | done |
| 2 Verna | [Dominica infra Octavam Ascensionis usque ad Feriam VI post Octavam](text/2-verna/25-dominica-infra-octavam-ascensionis.md) | 622–650 | done |
| 2 Verna | [Vigilia Pentecostes, Dominica Pentecostes cum Octava](text/2-verna/26-dominica-pentecostes.md) | 650–681 | done |
| 2 Verna | [Proprium Sanctorum: Festa Februarii, a die 7 ad 22](text/2-verna/27-festa-februarii-i.md) | 682–711 | done |
| 2 Verna | [Festa Februarii, a die 23 ad 28](text/2-verna/28-festa-februarii-ii.md) | 711–721 | done |
| 2 Verna | [Festa Martii, a die 4 ad 12](text/2-verna/29-festa-martii-i.md) | 721–741 | done |
| 2 Verna | [S. Patricii, S. Cyrilli Hierosolymitani](text/2-verna/30-festa-martii-ii.md) | 741–747 | done |
| 2 Verna | [S. Joseph Sponsi B. Mariæ Virginis, S. Benedicti](text/2-verna/31-s-joseph-sponsi-b-mariae-virginis.md) | 747–763 | done |
| 2 Verna | [S. Gabrielis Archangeli](text/2-verna/32-s-gabrielis-archangeli.md) | 763–779 | done |
| 2 Verna | [In Annuntiatione B. Mariæ Virginis, S. Joannis Damasceni, S. Joannis a Capistrano](text/2-verna/33-festa-martii-iii.md) | 779–795 | done |
| 2 Verna | [Septem Dolorum B. Mariæ Virginis](text/2-verna/34-septem-dolorum-b-mariae-virginis.md) | 795–812 | done |
| 2 Verna | [Festa Aprilis, a die 2 ad 11](text/2-verna/35-festa-aprilis-i.md) | 812–828 | done |
| 2 Verna | [Festa Aprilis, a die 13 ad 17](text/2-verna/36-festa-aprilis-ii.md) | 828–842 | done |
| 2 Verna | [Festa Aprilis, a die 21 ad 26](text/2-verna/37-festa-aprilis-iii.md) | 842–856 | done |
| 2 Verna | [Festa Aprilis, a die 27 ad 30](text/2-verna/38-festa-aprilis-iv.md) | 856–871 | done |
| 2 Verna | [Proper of Saints: Solemnity of St Joseph](text/2-verna/39-in-solemnitate-s-joseph.md) | 872–881 | done |
| 2 Verna | [Proper of Saints: days in the Octave of St Joseph](text/2-verna/40-infra-octavam-s-joseph.md) | 881–900 | done |
| 2 Verna | [Proper of Saints: Feasts of May (1–2 May)](text/2-verna/41-festa-maji-i.md) | 901–912 | done |
| 2 Verna | [Proper of Saints: Finding of the Holy Cross](text/2-verna/42-in-inventione-s-crucis.md) | 913–927 | done |
| 2 Verna | [Proper of Saints: Feasts of May (4–7 May)](text/2-verna/43-festa-maji-ii.md) | 927–942 | done |
| 2 Verna | [Proper of Saints: Apparition of St Michael](text/2-verna/44-in-apparitione-s-michaelis.md) | 942–957 | done |
| 2 Verna | [Proper of Saints: Feasts of May (9–12 May)](text/2-verna/45-festa-maji-iii.md) | 957–967 | done |
| 2 Verna | [Proper of Saints: Feasts of May (13–16 May)](text/2-verna/46-festa-maji-iv.md) | 967–980 | done |
| 2 Verna | [Proper of Saints: Feasts of May (17–20 May)](text/2-verna/47-festa-maji-v.md) | 981–996 | done |
| 2 Verna | [Proper of Saints: Feasts of May (25–28 May)](text/2-verna/48-festa-maji-vi.md) | 996–1013 | done |
| 2 Verna | [Proper of Saints: Feasts of May (29–31 May)](text/2-verna/49-festa-maji-vii.md) | 1013–1020 | done |
| 2 Verna | [Proper of Saints: Feasts of June (2–9 June)](text/2-verna/50-festa-junii-i.md) | 1020–1032 | done |
| 2 Verna | [Proper of Saints: Feasts of June (10–19 June)](text/2-verna/51-festa-junii-ii.md) | 1033–1044 | done |
| 2 Verna | [Commune Sanctorum: Commune Apostolorum et Evangelistarum](text/2-verna/52-commune-apostolorum.md) | [1]–[33] | done |
| 2 Verna | [Commune Sanctorum: Summorum Pontificum, unius Martyris extra Tempus Paschale](text/2-verna/53-commune-unius-martyris.md) | [33]–[53] | done |
| 2 Verna | [Commune Sanctorum: plurimorum Martyrum extra Tempus Paschale](text/2-verna/54-commune-plurimorum-martyrum.md) | [53]–[74] | done |
| 2 Verna | [Commune Sanctorum: unius aut plurimorum Martyrum Tempore Paschali](text/2-verna/55-commune-martyrum-tempore-paschali.md) | [74]–[84] | done |
| 2 Verna | [Commune Sanctorum: Confessoris Pontificis; Doctorum](text/2-verna/56-commune-confessoris-pontificis.md) | [84]–[111] | done |
| 2 Verna | [Commune Sanctorum: Confessoris non Pontificis; Abbatum](text/2-verna/57-commune-confessoris-non-pontificis.md) | [111]–[129] | done |
| 2 Verna | [Commune Sanctorum: Virginum](text/2-verna/58-commune-virginum.md) | [129]–[149] | done |
| 2 Verna | [Commune Sanctorum: non Virginum](text/2-verna/59-commune-non-virginum.md) | [149]–[159] | done |
| 2 Verna | [Commune Sanctorum: Dedicationis Ecclesiæ](text/2-verna/60-commune-dedicationis-ecclesiae.md) | [160]–[194] | done |
| 2 Verna | [Commune Sanctorum: Festorum B. Mariæ Virginis](text/2-verna/61-commune-festorum-b-mariae-virginis.md) | [195]–[211] | done |
| 2 Verna | [Officium S. Mariæ in Sabbato](text/2-verna/62-officium-s-mariae-in-sabbato.md) | [211]–[216] | done |
| 2 Verna | [Officium Parvum B. Mariæ Virginis](text/2-verna/63-officium-parvum-b-mariae-virginis.md) | [216]–[225] | done |
| 2 Verna | [Officium Defunctorum](text/2-verna/64-officium-defunctorum.md) | [226]–[250] | done |
| 2 Verna | [Psalmi Graduales](text/2-verna/65-psalmi-graduales.md) | [251]–[252] | done |
| 2 Verna | [Septem Psalmi Pænitentiales cum Litaniis](text/2-verna/66-septem-psalmi-paenitentiales.md) | [252]–[263] | done |
| 2 Verna | [Ordo Commendationis animæ](text/2-verna/67-ordo-commendationis-animae.md) | [263]–[270] ([269] missing from the scan) | done |
| 2 Verna | [Benedictio mensæ](text/2-verna/68-benedictio-mensae.md) | [271]–[274] | done |
| 2 Verna | [Itinerarium](text/2-verna/69-itinerarium.md) | [274]–[275] | done |
| 2 Verna | [Preces ante et post Missam](text/2-verna/70-preces-ante-et-post-missam.md) | [276]–[294] | done |
| 2 Verna | [Litaniæ; Consecratio Ss. Cordi Jesu](text/2-verna/71-litaniae-et-consecratio-ss-cordi-jesu.md) | [295]–[301] | done |
| 2 Verna | [Benedictiones variæ; Formulæ brevissimæ](text/2-verna/72-benedictiones-variae-et-formulae-brevissimae.md) | [301]–[305] | done |
| 3 Æstiva | [Ordinarium divini Officii](text/3-aestiva/01-ordinarium.md) | 1–29 | done |
| 3 Æstiva | [Psalterium: Dominica](text/3-aestiva/02-psalterium-dominica.md) | 30–64 | done |
| 3 Æstiva | [Psalterium: Feria II](text/3-aestiva/03-psalterium-feria-ii.md) | 64–98 | done |
| 3 Æstiva | [Psalterium: Feria III](text/3-aestiva/04-psalterium-feria-iii.md) | 98–131 | done |
| 3 Æstiva | [Psalterium: Feria IV](text/3-aestiva/05-psalterium-feria-iv.md) | 131–167 | done |
| 3 Æstiva | [Psalterium: Feria V](text/3-aestiva/06-psalterium-feria-v.md) | 167–201 | done |
| 3 Æstiva | [Psalterium: Feria VI](text/3-aestiva/07-psalterium-feria-vi.md) | 201–238 | done |
| 3 Æstiva | [Psalterium: Sabbato](text/3-aestiva/08-psalterium-sabbato.md) | 238–274 | done |
| 3 Æstiva | [Dominica I post Pentecosten: In Festo Ss. Trinitatis; Feriæ II–IV](text/3-aestiva/09-in-festo-ss-trinitatis.md) | 275–293 | done |
| 3 Æstiva | [In Festo Ss. Corporis Christi](text/3-aestiva/10-in-festo-ss-corporis-christi.md) | 294–310 | done |
| 3 Æstiva | [Infra Octavam et in Octava Ss. Corporis Christi; Dominica II post Pentecosten](text/3-aestiva/11-infra-octavam-ss-corporis-christi.md) | 310–343 | done |
| 3 Æstiva | [Feria VI: Sacratissimi Cordis Jesu](text/3-aestiva/12-in-festo-sacratissimi-cordis-jesu.md) | 343–363 | done |
| 3 Æstiva | [Infra Octavam et in Octava Ss. Cordis Jesu; Dominica III post Pentecosten](text/3-aestiva/13-infra-octavam-ss-cordis-jesu.md) | 363–398 | done |
| 3 Æstiva | [Dominicæ IV–VI post Pentecosten cum hebdomadis](text/3-aestiva/14-dominicae-iv-vi-post-pentecosten.md) | 399–432 | done |
| 3 Æstiva | [Dominicæ VII–IX post Pentecosten cum hebdomadis](text/3-aestiva/15-dominicae-vii-ix-post-pentecosten.md) | 432–464 | done |
| 3 Æstiva | [Dominicæ X–XI post Pentecosten cum hebdomadis](text/3-aestiva/16-dominicae-x-xi-post-pentecosten.md) | 464–485 | done |
| 3 Æstiva | [Dominicæ I–III Augusti cum hebdomadis](text/3-aestiva/17-dominicae-i-iii-augusti.md) | 485–513 | done |
| 3 Æstiva | [Dominicæ IV–V Augusti cum hebdomadis](text/3-aestiva/18-dominicae-iv-v-augusti.md) | 513–532 | done |
| 3 Æstiva | [Homiliæ et Orationes in Dominicis a IV usque ad XV post Pentecosten](text/3-aestiva/19-homiliae-post-pentecosten.md) | 532–555 | done |
| 3 Æstiva | [Festa Maji : 18–26 Maji](text/3-aestiva/20-festa-maji-i.md) | 556–576 | done |
| 3 Æstiva | [Festa Maji : 27–31 Maji](text/3-aestiva/21-festa-maji-ii.md) | 576–591 | done |
| 3 Æstiva | [Festa Junii : 2–11 Junii](text/3-aestiva/22-festa-junii-i.md) | 591–612 | done |
| 3 Æstiva | [Festa Junii : 12–18 Junii](text/3-aestiva/23-festa-junii-ii.md) | 612–628 | done |
| 3 Æstiva | [Festa Junii : 19–23 Junii](text/3-aestiva/24-festa-junii-iii.md) | 628–645 | done |
| 3 Æstiva | [In Nativitate S. Joannis Baptistæ](text/3-aestiva/25-in-nativitate-s-joannis-baptistae.md) | 645–659 | done |
| 3 Æstiva | [Festa Junii : 25–28 Junii](text/3-aestiva/26-festa-junii-iv.md) | 659–675 | done |
| 3 Æstiva | [Ss. Apostolorum Petri et Pauli](text/3-aestiva/27-ss-petri-et-pauli.md) | 676–697 | done |
| 3 Æstiva | [Pretiosissimi Sanguinis D. N. J. C.](text/3-aestiva/28-pretiosissimi-sanguinis.md) | 697–714 | done |
| 3 Æstiva | [In Visitatione B. Mariæ Virginis](text/3-aestiva/29-in-visitatione-b-mariae-virginis.md) | 715–721 | done |
| 3 Æstiva | [Festa Julii I (3–7 Julii)](text/3-aestiva/30-festa-julii-i.md) | 721–743 | done |
| 3 Æstiva | [Festa Julii II (8–15 Julii)](text/3-aestiva/31-festa-julii-ii.md) | 743–764 | done |
| 3 Æstiva | [Festa Julii III (16–19 Julii)](text/3-aestiva/32-festa-julii-iii.md) | 764–779 | done |
| 3 Æstiva | [Festa Julii IV (20–24 Julii)](text/3-aestiva/33-festa-julii-iv.md) | 779–796 | done |
| 3 Æstiva | [Festa Julii V (S. Jacobi – S. Ignatii)](text/3-aestiva/34-festa-julii-v.md) | 796–813 | done |
| 3 Æstiva | [Festa Augusti I (1–3 Augusti)](text/3-aestiva/35-festa-augusti-i.md) | 813–833 | done |
| 3 Æstiva | [Festa Augusti II (4–5 Augusti)](text/3-aestiva/36-festa-augusti-ii.md) | 833–838 | done |
| 3 Æstiva | [In Transfiguratione D. N. J. C. (6 Augusti)](text/3-aestiva/37-in-transfiguratione.md) | 838–855 | done |
| 3 Æstiva | [Festa Augusti III (7–9 Augusti)](text/3-aestiva/38-festa-augusti-iii.md) | 855–866 | done |
| 3 Æstiva | [S. Laurentii Martyris (10 Augusti)](text/3-aestiva/39-s-laurentii.md) | 867–880 | done |
| 3 Æstiva | [Festa Augusti IV (11–14 Augusti)](text/3-aestiva/40-festa-augusti-iv.md) | 880–887 | done |
| 3 Æstiva | [In Assumptione B. Mariæ V. (15 Augusti)](text/3-aestiva/41-in-assumptione.md) | 887–896 | done |
| 3 Æstiva | [In Assumptione B. Mariæ V.: novum Officium (inserted booklet of 1951)](text/3-aestiva/42-in-assumptione-novum-officium.md) | 1–24 of the booklet | done |
| 3 Æstiva | [Festa Augusti V (16–20 Augusti)](text/3-aestiva/43-festa-augusti-v.md) | 896–915 | done |
| 3 Æstiva | [Festa Augusti VI (21–22 Augusti)](text/3-aestiva/44-festa-augusti-vi.md) | 915–923 | done |
| 3 Æstiva | [Die 22 Augusti: Festum Immaculati Cordis B. Mariæ Virginis (inserted booklet of 1945)](text/3-aestiva/45-immaculati-cordis-b-mariae-virginis.md) | 1–7 of the booklet | done |
| 3 Æstiva | [Festa Augusti VII (23–27 Augusti)](text/3-aestiva/46-festa-augusti-vii.md) | 924–937 | done |
| 3 Æstiva | [Festa Augusti VIII (28–29 Augusti)](text/3-aestiva/47-festa-augusti-viii.md) | 937–949 | done |
| 3 Æstiva | [Festa Augusti IX (30–31 Augusti); Festa Septembris (1–2 Septembris)](text/3-aestiva/48-festa-augusti-ix-et-septembris.md) | 949–959 | done |
| 3 Æstiva | [Commune Sanctorum: In Vigiliis Apostolorum, Commune Apostolorum et Evangelistarum](text/3-aestiva/49-commune-apostolorum.md) | [1]–[28] | done |
| 3 Æstiva | [Commune Sanctorum: Summorum Pontificum, unius Martyris](text/3-aestiva/50-commune-unius-martyris.md) | [28¹]–[48] | done |
| 3 Æstiva | [Commune Sanctorum: plurimorum Martyrum](text/3-aestiva/51-commune-plurimorum-martyrum.md) | [49]–[68] | done |
| 3 Æstiva | [Commune Sanctorum: Confessoris Pontificis, Doctorum](text/3-aestiva/52-commune-confessoris-pontificis.md) | [69]–[93] | done |
| 3 Æstiva | [Commune Sanctorum: Confessoris non Pontificis, Abbatum](text/3-aestiva/53-commune-confessoris-non-pontificis.md) | [94]–[111] | done |
| 3 Æstiva | [Commune Sanctorum: Virginum](text/3-aestiva/54-commune-virginum.md) | [111]–[130] | done |
| 3 Æstiva | [Commune Sanctorum: non Virginum](text/3-aestiva/55-commune-non-virginum.md) | [130]–[140] | done |
| 3 Æstiva | [Commune Sanctorum: Dedicationis Ecclesiæ](text/3-aestiva/56-commune-dedicationis-ecclesiae.md) | [140]–[173] | done |
| 3 Æstiva | [Commune Sanctorum: Festorum B. Mariæ Virginis](text/3-aestiva/57-commune-festorum-b-mariae-virginis.md) | [174]–[189] | done |
| 3 Æstiva | [Commune Sanctorum: Officium S. Mariæ in Sabbato](text/3-aestiva/58-officium-s-mariae-in-sabbato.md) | [189]–[195] | done |
| 3 Æstiva | [Commune Sanctorum: Officium Parvum B. Mariæ Virginis](text/3-aestiva/59-officium-parvum-b-mariae-virginis.md) | [195]–[201] | done |
| 3 Æstiva | [Officium Defunctorum](text/3-aestiva/60-officium-defunctorum.md) | [202]–[226] | done |
| 3 Æstiva | [Psalmi Graduales](text/3-aestiva/61-psalmi-graduales.md) | [227]–[228] | done |
| 3 Æstiva | [Septem Psalmi Pænitentiales cum Litaniis](text/3-aestiva/62-septem-psalmi-paenitentiales.md) | [228]–[239] | done |
| 3 Æstiva | [Ordo Commendationis animæ](text/3-aestiva/63-ordo-commendationis-animae.md) | [239]–[246] | done |
| 3 Æstiva | [Benedictio mensæ](text/3-aestiva/64-benedictio-mensae.md) | [247]–[249] | done |
| 3 Æstiva | [Itinerarium](text/3-aestiva/65-itinerarium.md) | [249]–[250] | done |
| 3 Æstiva | [Preces ante et post Missam](text/3-aestiva/66-preces-ante-et-post-missam.md) | [251]–[269] | done |
| 3 Æstiva | [Litaniæ; Consecratio Sacratissimo Cordi Jesu](text/3-aestiva/67-litaniae-et-consecratio-ss-cordi-jesu.md) | [270]–[276] | done |
| 3 Æstiva | [Benedictiones variæ; Formulæ brevissimæ](text/3-aestiva/68-benedictiones-variae-et-formulae-brevissimae.md) | [276]–[280] | done |
| 4 Autumnalis | [Ordinarium divini Officii](text/4-autumnalis/01-ordinarium.md) | 1–30 | done |
| 4 Autumnalis | [Psalterium: Dominica](text/4-autumnalis/02-psalterium-dominica.md) | 31–66 | done |
| 4 Autumnalis | [Psalterium: Feria II](text/4-autumnalis/03-psalterium-feria-ii.md) | 66–99 | done |
| 4 Autumnalis | [Psalterium: Feria III](text/4-autumnalis/04-psalterium-feria-iii.md) | 100–132 | done |
| 4 Autumnalis | [Psalterium: Feria IV](text/4-autumnalis/05-psalterium-feria-iv.md) | 132–168 | done |
| 4 Autumnalis | [Psalterium: Feria V](text/4-autumnalis/06-psalterium-feria-v.md) | 169–202 | done |
| 4 Autumnalis | [Psalterium: Feria VI](text/4-autumnalis/07-psalterium-feria-vi.md) | 203–240 | done |
| 4 Autumnalis | [Psalterium: Sabbato](text/4-autumnalis/08-psalterium-sabbato.md) | 240–277 | done |
| 4 Autumnalis | [Dominicæ I–II Septembris](text/4-autumnalis/09-dominicae-i-ii-septembris.md) | 278–298 | done |
| 4 Autumnalis | [Dominicæ III–V Septembris; Quatuor Tempora](text/4-autumnalis/10-dominicae-iii-v-septembris.md) | 298–331 | done |
| 4 Autumnalis | [Dominicæ I–II Octobris](text/4-autumnalis/11-dominicae-i-ii-octobris.md) | 331–353 | done |
| 4 Autumnalis | [Dominicæ III–IV Octobris](text/4-autumnalis/12-dominicae-iii-iv-octobris.md) | 353–374 | done |
| 4 Autumnalis | [Dominica V Octobris](text/4-autumnalis/13-dominica-v-octobris.md) | 374–383 | done |
| 4 Autumnalis | [Dominica I Novembris](text/4-autumnalis/14-dominica-i-novembris.md) | 384–394 | done |
| 4 Autumnalis | [Dominica II Novembris](text/4-autumnalis/15-dominica-ii-novembris.md) | 394–404 | done |
| 4 Autumnalis | [Dominica III Novembris](text/4-autumnalis/16-dominica-iii-novembris.md) | 404–415 | done |
| 4 Autumnalis | [Dominica IV Novembris](text/4-autumnalis/17-dominica-iv-novembris.md) | 416–425 | done |
| 4 Autumnalis | [Dominica V Novembris](text/4-autumnalis/18-dominica-v-novembris.md) | 425–434 | done |
| 4 Autumnalis | [Homiliæ et Orationes in Dominicis post Pentecosten](text/4-autumnalis/19-homiliae-post-pentecosten.md) | 434–466 | done |
| 4 Autumnalis | [Proprium Sanctorum: Festa Augusti](text/4-autumnalis/20-festa-augusti.md) | 467–476 | done |
| 4 Autumnalis | [Festa Septembris I](text/4-autumnalis/21-festa-septembris-i.md) | 476–500 | done |
| 4 Autumnalis | [In Exaltatione S. Crucis](text/4-autumnalis/22-in-exaltatione-s-crucis.md) | 501–515 | done |
| 4 Autumnalis | [Septem Dolorum B. Mariæ Virginis](text/4-autumnalis/23-septem-dolorum.md) | 515–531 | done |
| 4 Autumnalis | [Festa Septembris II](text/4-autumnalis/24-festa-septembris-ii.md) | 531–554 | done |
| 4 Autumnalis | [S. Matthæi; Festa Septembris III](text/4-autumnalis/25-s-matthaei.md) | 555–573 | done |
| 4 Autumnalis | [In Dedicatione S. Michaëlis Archangeli](text/4-autumnalis/26-in-dedicatione-s-michaelis.md) | 573–588 | done |
| 4 Autumnalis | [S. Hieronymi](text/4-autumnalis/27-s-hieronymi.md) | 588–593 | done |
| 4 Autumnalis | [Ss. Angelorum Custodum](text/4-autumnalis/28-ss-angelorum-custodum.md) | 593–607 | done |
| 4 Autumnalis | [Festa Octobris I](text/4-autumnalis/29-festa-octobris-i.md) | 607–619 | done |
| 4 Autumnalis | [Sacratissimi Rosarii B. Mariæ Virginis](text/4-autumnalis/30-sacratissimi-rosarii.md) | 619–634 | done |
| 4 Autumnalis | [Festa Octobris II](text/4-autumnalis/31-festa-octobris-ii.md) | 635–644 | done |
| 4 Autumnalis | [Maternitatis B. Mariæ Virginis](text/4-autumnalis/32-maternitatis-b-mariae-virginis.md) | 644–652 | done |
| 4 Autumnalis | [Festa Octobris III](text/4-autumnalis/33-festa-octobris-iii.md) | 653–668 | done |
| 4 Autumnalis | [S. Lucæ; Festa Octobris IV](text/4-autumnalis/34-festa-octobris-iv.md) | 668–679 | done |
| 4 Autumnalis | [S. Raphaëlis Archangeli](text/4-autumnalis/35-s-raphaelis.md) | 679–695 | done |
| 4 Autumnalis | [In Festo D. N. Jesu Christi Regis](text/4-autumnalis/36-in-festo-d-n-jesu-christi-regis.md) | 696–713 | done |
| 4 Autumnalis | [Festa Octobris V; Ss. Simonis et Judæ](text/4-autumnalis/37-festa-octobris-v.md) | 713–721 | done |
| 4 Autumnalis | [In Festo Omnium Sanctorum](text/4-autumnalis/38-in-festo-omnium-sanctorum.md) | 722–737 | done |
| 4 Autumnalis | [In Commemoratione Omnium Fidelium Defunctorum](text/4-autumnalis/39-in-commemoratione-omnium-fidelium-defunctorum.md) | 737–755 | done |
| 4 Autumnalis | [Infra Octavam Omnium Sanctorum](text/4-autumnalis/40-infra-octavam-omnium-sanctorum.md) | 755–774 | done |
| 4 Autumnalis | [In Dedicatione Archibasilicæ Ss. Salvatoris](text/4-autumnalis/41-in-dedicatione-archibasilicae.md) | 775–778 | done |
| 4 Autumnalis | [S. Andreæ Avellini](text/4-autumnalis/42-s-andreae-avellini.md) | 779–783 | done |
| 4 Autumnalis | [S. Martini](text/4-autumnalis/43-s-martini.md) | 783–796 | done |
| 4 Autumnalis | [Festa Novembris I](text/4-autumnalis/44-festa-novembris-i.md) | 797–801 | done |
| 4 Autumnalis | [Festa Novembris II](text/4-autumnalis/45-festa-novembris-ii.md) | 802–816 | done |
| 4 Autumnalis | [In Dedicatione Basilicarum Ss. Petri et Pauli](text/4-autumnalis/46-in-dedicatione-basilicarum.md) | 816–819 | done |
| 4 Autumnalis | [Festa Novembris III](text/4-autumnalis/47-festa-novembris-iii.md) | 819–825 | done |
| 4 Autumnalis | [In Præsentatione B. Mariæ Virginis](text/4-autumnalis/48-in-praesentatione-b-mariae-virginis.md) | 825–828 | done |
| 4 Autumnalis | [S. Cæciliæ](text/4-autumnalis/49-s-caeciliae.md) | 828–842 | done |
| 4 Autumnalis | [S. Clementis I](text/4-autumnalis/50-s-clementis-i.md) | 842–848 | done |
| 4 Autumnalis | [Festa Novembris IV](text/4-autumnalis/51-festa-novembris-iv.md) | 848–855 | done |
| 4 Autumnalis | [Festa Novembris V](text/4-autumnalis/52-festa-novembris-v.md) | 855–861 | done |
| 4 Autumnalis | [S. Andreæ Apostoli](text/4-autumnalis/53-s-andreae-apostoli.md) | 861–874 | done |
| 4 Autumnalis | [Festum Decembris: S. Bibianæ](text/4-autumnalis/54-festum-decembris.md) | 875–877 | done |
| 4 Autumnalis | [Commune Sanctorum: In Vigiliis Apostolorum, Commune Apostolorum et Evangelistarum](text/4-autumnalis/55-commune-apostolorum.md) | [1]–[28] | done |
| 4 Autumnalis | [Commune Sanctorum: Summorum Pontificum, unius Martyris](text/4-autumnalis/56-commune-unius-martyris.md) | [28¹]–[48] | done |
| 4 Autumnalis | [Commune Sanctorum: plurimorum Martyrum](text/4-autumnalis/57-commune-plurimorum-martyrum.md) | [49]–[68] | done |
| 4 Autumnalis | [Commune Sanctorum: Confessoris Pontificis, Doctorum](text/4-autumnalis/58-commune-confessoris-pontificis.md) | [69]–[93] | done |
| 4 Autumnalis | [Commune Sanctorum: Confessoris non Pontificis, Abbatum](text/4-autumnalis/59-commune-confessoris-non-pontificis.md) | [94]–[111] | done |
| 4 Autumnalis | [Commune Sanctorum: Virginum](text/4-autumnalis/60-commune-virginum.md) | [111]–[130] | done |
| 4 Autumnalis | [Commune Sanctorum: non Virginum](text/4-autumnalis/61-commune-non-virginum.md) | [130]–[140] | done |
| 4 Autumnalis | [Commune Sanctorum: Dedicationis Ecclesiæ](text/4-autumnalis/62-commune-dedicationis-ecclesiae.md) | [140]–[173] | done |
| 4 Autumnalis | [Commune Sanctorum: Festorum B. Mariæ Virginis](text/4-autumnalis/63-commune-festorum-b-mariae-virginis.md) | [174]–[189] | done |
| 4 Autumnalis | [Commune Sanctorum: Officium S. Mariæ in Sabbato](text/4-autumnalis/64-officium-s-mariae-in-sabbato.md) | [189]–[195] | done |
| 4 Autumnalis | [Commune Sanctorum: Officium Parvum B. Mariæ Virginis](text/4-autumnalis/65-officium-parvum-b-mariae-virginis.md) | [195]–[201] | done |
| 4 Autumnalis | [Officium Defunctorum](text/4-autumnalis/66-officium-defunctorum.md) | [202]–[226] | done |
| 4 Autumnalis | [Psalmi Graduales](text/4-autumnalis/67-psalmi-graduales.md) | [227]–[228] | done |
| 4 Autumnalis | [Septem Psalmi Pænitentiales cum Litaniis](text/4-autumnalis/68-septem-psalmi-paenitentiales.md) | [228]–[239] | done |
| 4 Autumnalis | [Ordo Commendationis animæ](text/4-autumnalis/69-ordo-commendationis-animae.md) | [239]–[246] | done |
| 4 Autumnalis | [Benedictio mensæ](text/4-autumnalis/70-benedictio-mensae.md) | [247]–[249] | done |
| 4 Autumnalis | [Itinerarium](text/4-autumnalis/71-itinerarium.md) | [249]–[250] | done |
| 4 Autumnalis | [Preces ante et post Missam](text/4-autumnalis/72-preces-ante-et-post-missam.md) | [251]–[269] | done |
| 4 Autumnalis | [Litaniæ; Consecratio Sacratissimo Cordi Jesu](text/4-autumnalis/73-litaniae-et-consecratio-ss-cordi-jesu.md) | [270]–[276] | done |
| 4 Autumnalis | [Benedictiones variæ; Formulæ brevissimæ](text/4-autumnalis/74-benedictiones-variae-et-formulae-brevissimae.md) | [276]–[280] | done |

The scans hold 5,120 pages. Pages xij–xiij of volume 1 were not scanned: `brev_1-1.pdf` goes from p. xj (its page 10) to p. xiv (page 11). Their text is supplied, between two `lacuna` comments, from the same chapter in the *Missale Romanum*, Pustet ([archive.org](https://archive.org/details/bc.radom.pl.Missale_romanum_skaryszew), pp. (9)–(10)), compared with the *Breviarium Romanum*, Pustet 1902 ([archive.org](https://archive.org/details/l-breviarium-romanum-ex-decreto-ss.-concilii-tridentini-restitutum-v.-1-pars-hiemalis-ratyzbona-1902), pp. 18–19). Page [269] of volume 2 was not scanned either: `brev_2-27.pdf` goes from p. [268] (its page 16) to p. [270] (page 17). Its text is supplied from the same prayers in volume 1, between two `lacuna` comments. Page [303] of volume 2 was scanned twice, and the scan of that volume begins at p. 1 and ends at p. [305], without title pages or index. The scan of volume 3 likewise begins at p. 1 and ends at p. [280]. Nothing is missing at `brev_4-24.pdf`: part 4-23 ends at p. [269] and part 4-25 begins at p. [270].

Pages [1]–[189] and [202]–[280] of volume 3 are, with few exceptions, printed from the same plates as volume 1. There the text of volume 1 was carried over, the two scans were laid over each other to find the places that differ, and those places, with the pages set anew, were read from volume 3.

One table departs from the print: the *Tabella temporaria Festorum mobilium* (p. xxij) now gives 2027–2057. The printed years, 1942–1974, are in `src/1-hiemalis/tabella-temporaria-1942-1974.tsv`.

The pictures of all four volumes are already extracted (`images/`, listed by scan page in `images/images.tsv`). They are placed in the text as each page is transcribed.

## Files

- `text/`: the reading text, in Pandoc Markdown. **Generated; do not edit.** View it with, for example, `pandoc -s -c ../breviarium.css 01-ordinarium.md -o out.html`. GitHub shows the `{.class}` marks literally.
- `src/`: the transcription itself, in a compact notation. Edit this, then run `python3 breviarium/tools/build.py`.
- `src/*/pending.tsv`: link targets on pages not yet transcribed.
- `CONVENTIONS.md`: markup and notation.
- `SIC.md`: list of the misprints kept as printed, by volume and page.
- `CORRIGENDA.md`: list of the misprints corrected in the text, with the reading of the print.
- `tools/reuse.py`: fills in text that the book prints again, once compared with the new page (see `CONVENTIONS.md`).
- `tools/images.py`: cuts and cleans the pictures.
