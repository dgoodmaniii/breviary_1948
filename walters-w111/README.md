# Walters Ms. W.111: transcription

A transcription of the Franciscan Liturgical Psalter, Walters Art Museum, Ms. W.111 (Cologne, late 13th century, with later additions), all 522 sides, fols. 1r–261v. It was made from the scans on [The Digital Walters](https://www.thedigitalwalters.org/Data/WaltersManuscripts/html/W111/). The museum page licenses the images under CC BY 3.0. The images are not copied here; each folio heading links to its scan.

There are two versions of the same text, with the same file names:

- **[reading/](reading/)**: for reading. Every abbreviation is written out in full, with no marks. Verses run on across page turns; small folio numbers link to the scans. Notes on slips and missing words are footnotes. Notes on decoration are left out.
- **The files listed below**: for checking. Letters I supplied are in *italics*, each side has its own heading, and all the notes are shown.

| Read | Check | Folios | Contents |
|---|---|---|---|
| [01-calendar](reading/01-calendar.md) | [details](01-calendar.md) | 1r–7v | Calendar |
| [02-breviary-texts](reading/02-breviary-texts.md) | [details](02-breviary-texts.md) | 8r–20r | Added hymns, antiphons, invitatories and versicles |
| [03-prayers](reading/03-prayers.md) | [details](03-prayers.md) | 20v–23v | Added prayers |
| [04-psalter-sunday](reading/04-psalter-sunday.md) | [details](04-psalter-sunday.md) | 24r–68r | Psalms 2–25, Sunday matins and lauds |
| [05-psalter-monday](reading/05-psalter-monday.md) | [details](05-psalter-monday.md) | 68v–92r | Psalms 26–37, Monday |
| [06-psalter-tuesday](reading/06-psalter-tuesday.md) | [details](06-psalter-tuesday.md) | 92v–113r | Psalms 38–51, Tuesday |
| [07-psalter-wednesday](reading/07-psalter-wednesday.md) | [details](07-psalter-wednesday.md) | 113v–131v | Psalms 52–67, Wednesday |
| [08-psalter-thursday](reading/08-psalter-thursday.md) | [details](08-psalter-thursday.md) | 132r–157v | Psalms 68–79, Thursday |
| [09-psalter-friday](reading/09-psalter-friday.md) | [details](09-psalter-friday.md) | 158r–177v | Psalms 80–96, Friday |
| [10-psalter-saturday](reading/10-psalter-saturday.md) | [details](10-psalter-saturday.md) | 178r–204v | Psalms 97–108, Saturday |
| [11-psalter-vespers-and-hours](reading/11-psalter-vespers-and-hours.md) | [details](11-psalter-vespers-and-hours.md) | 205r–260v | Psalms 109–147, vespers, Prime to None, Compline, Athanasian Creed |
| [12-added-collect](reading/12-added-collect.md) | [details](12-added-collect.md) | 261r–v | Added collect *Pietate tua* |

Psalms are numbered as in the Vulgate. Psalms used at lauds, Prime or Compline stand where the manuscript has them, not in number order.

## Conventions

These apply to the checking version. The reading version differs only as described above.

- *Italics*: letters supplied in expanding an abbreviation. Stock formulas cut to a few letters are completed too (*Et ne* to *Et ne nos inducas in tentacionem*, *Tu* to *Tu autem domine*, *Per* to *Per dominum nostrum*); those words are mine, from common liturgical use. Cues that give the opening words of a psalm, prayer or antiphon in full, such as *Miserere mei deus*, are left as cues. **Bold**: rubrics, written in red.
- `[ed.: …]`: a note by the transcriber. Headings in bracketed italics, such as *[Psalm 26]*, are also editorial.
- `[?]`: doubtful reading. `[abc]`: letters lost, or an initial that was never painted.
- The scribe's spelling is kept (*e* for *æ*, *michi*, *nichil*, *i* and *j* as written). The letters *u* and *v* also follow the manuscript, so the same word can appear both ways (*unus*, *vnus*). The rounded painted capital is given as *U* and the pointed one as *V*. Where a word or its first letter is abbreviated or supplied, the choice is editorial. Slips are kept too, usually with "sic".
- Greek-style abbreviations of the names of Christ and Jesus are expanded (*Christus*, *Iesus*). Some have a note giving the written form.
- Punctuation is normalized: a colon marks the pause in the middle of a verse, and a full stop the end. The manuscript has several marks for these and often leaves them out.
- Each verse has its own line. Line breaks in the manuscript are not shown. A word divided between two sides ends with a hyphen.

## How far it was checked

- Every side was read from its scan.
- The psalms were then compared by program with a printed Vulgate psalter (the Divinum Officium text). Differences not already noted as slips, other than spelling, were looked at again on the scans. An oversight there would show up as a word that also fits the printed text.
- The calendar, hymns, lessons, prayers and other texts outside the psalms were read a second time against the scans, with close-ups of hard places. This corrected about a dozen readings. The heavily abbreviated added leaves (fols. 8r–23v and 261) are still the least certain part. A few places remain doubtful and are marked `[?]`.
- No one else has checked the transcription. Expansions such as *-cio* or *-tio* and *quoniam* are judgments.

## Things to know about the manuscript and scans

- A leaf with Psalm 1 is missing after fol. 25, and at least one leaf is lost between fols. 204 and 205.
- The site files three scans out of order: image 210 is fol. 101v, 211 is fol. 102r and 209 is fol. 102v. The links here are corrected.
- The bottom of fol. 260v is badly worn. Its last seven lines were read with the help of the known text of the Creed.

## Rebuilding

The Markdown files are generated. Edit `src/*.txt`, whose markup is described at the top of `build.py`, and run:

```bash
python3 build.py
```
