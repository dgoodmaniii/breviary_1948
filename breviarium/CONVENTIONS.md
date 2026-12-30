# Conventions

## Output markup

Everything is marked by meaning; there are no `#` headings.

- **Headings** are spans in a `::: heading` block: `.part`, `.title`, `.hour`, `.nocturn`, `.day`, `.season` (Per Annum, Tempore Adventus), `.variant` (the case a text is for), `.lesson`, `.capitulum`, `.citation`, `.hymn`, `.canticle`, `.psalm`, `.oration`, `.antiphon`, `.absolution`, `.blessing`, `.preces`, `.creed`, `.office` (In Officio feriali, In Festis novem Lectionum), `.section`, `.feast`, `.rank` (I classis, Semiduplex), `.source` (the book or author a lesson is read from).
- **Rubrics** are `[…]{.rubric}`. Words printed in black inside a rubric (texts to be said) stay outside the span.
- **Labels** in the text have their own class: `[Ant.]{.antiphon}`, `[Invitat.]{.invitatory}`, `[Bened.]{.blessing}`, `[br.]{.responsory}`, `[Ps. 94]{.psalm}`.
- **Words quoted or named** inside the general rubrics (`Te Deum`, `Officium de Nobiliori`) are `[…]{.quotation}`: there the rubric itself is the running text.
- **Tables** are pipe tables. The ditto marks of the print are written out in full.
- **Initials** are `[D]{.lettrine}ómine`. A boxed ornamental initial also names its picture: `[A]{.lettrine image="…/A.png"}`.
- **Pictures** stand where they are printed: `![description](…){.headpiece}` or `{.tailpiece}`.
- **Page starts** are invisible anchors `[]{#pg-12}`, after a comment naming the scan page.
- Spelling, accents and the spaced colon are as printed. Misprints are kept, with a comment `<!-- sic: … -->`, and listed in `SIC.md`; those that have been corrected have `<!-- corr: printed … -->` with the reading of the print, and are listed in `CORRIGENDA.md`. Leaves missing from the scan are marked `<!-- lacuna: … -->`, and matter not in the print `<!-- editorial: … -->`.
- Running heads, signature marks and colour are not recorded.

## Cross-references

- Every reference links to the **text it refers to**, not to a page. That covers bare page numbers (`Ps. 94 Veníte. 3` links to `#psalmus-94`), cues printed in short (`Deus, in adjutórium.`) and `ut infra` / `ut supra`.
- Ids are unique within a volume. Each volume's references stay in that volume, as in print.
- A reference to a page not yet transcribed appears as plain text with `<!-- ref pending: #id, p. N -->`. It becomes a link by itself when its target is transcribed.
- The numbers in the tables of occurrence and concurrence link to the rule they stand for. The titles of the general rubrics are `#rubrica-iv`, their paragraphs `#rubrica-iv-4`; those of the *Additiones et Variationes*, `#variationes-iv-7`.
- General directions with no single target ("ut in Proprio de Tempore", for whichever Sunday it is) are left unlinked.

## Source notation (`src/`)

| Source | Meaning |
|---|---|
| `⟦12⟧` | printed page 12 begins |
| `⟦C12⟧`, `⟦C28-3⟧` | printed page [12], [28³] begins: the pages numbered in brackets, from the Commune Sanctorum on (`#pg-C12`, `#pg-C28-3`); `C33-4` in volume 2 is the unnumbered title page after [33³], which the book itself cites as [33] |
| `⟦A12⟧`, `⟦H3⟧` | volume 3 only: page 12 of the inserted booklet with the new Office of the Assumption, page 3 of that of the Immaculate Heart, each with its own numbering (`#pg-A12`, `#pg-H3`) |
| `⟦xxiv⟧` | page of the front matter, numbered in roman (`#pg-xxiv`) |
| `= hour: Ad Laudes #id` | heading line; ` ; ` separates two parts on one line |
| `{…}` | rubric |
| `{ant\|Ant.}` | label (`ant`, `inv`, `ps`, `ben`, `br`, `abs`, `cap`, `hymn`, `ver`, `sea`; `q` words quoted; `n` an epact printed in black, *nigra*) |
| `Ant: text` | antiphon printed in full |
| `Ant> words` | opening words of an antiphon; linked to the next `Ant:` that begins with them |
| `%% id \| old=>new \| ⟦54⟧Words` | the text under `#id` again, with its differences and page turns (filled in by `reuse.py`) |
| `%> FILE :: first :: last \| …` | the same, for a run of text in another file |
| `^D^`, `^^A^`, `^^O-minor^` | initial; boxed ornamental initial; the same from the smaller block |
| `\| a \| b \|` lines | table, the first line its heads |
| `- text` lines | list |
| `^[text]` | footnote |
| `@id@` | anchor |
| `[text](#id)` | cross-reference |
| `/ line` | verse line |
| `= psalm: Psalmus 17, i` | gets the id `psalmus-17-i` by itself; if the psalm is printed again, `psalmus-17-i-feria-ii`, and so on |
| `! file \| class \| description` | picture |

`build.py` stops with an error on an unknown or duplicate id, on page markers out of order, and on a missing picture.

## Pictures

They are cut at the native 300 dpi of the scan and never enlarged or redrawn. Paper tone, show-through and specks are removed; the picture is straightened and trimmed to its ink. The boxed initials are one alphabet used about 1,675 times, so `images/initials/` holds one clean impression of each letter. Their letters in `images.tsv` were grouped by machine and are confirmed as each page is read.
