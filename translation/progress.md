# Progress on ud #10

## 2026-12-18 · Batch 1 · Foreword

Read the translator’s introduction and 0:0.1–0:12.14 in parallel with Uversa Press.
The 172 positions include 171 Russian verses and the heading at 0:12.10.
Reviewed the 59 Russian notes at 45 paragraphs, 11 active English notes, two retired
English notes and both press variants. Recorded 357 [observations](glossary.tsv) from
134 paragraphs, including alternate senses. The [paper record](papers/000.md) gives
the comparison and index trails. The revisions below describe the original survey.

Tigran approved the corrections at 0:9.1 and 0:10.1. Both are in `a108923` on
local `main`. See the [decisions](decisions.md). The remaining [questions](questions.md)
are under review. The private `var/codex/foreword.html` preview predates these corrections.

| Checkout | Revision | Evidence |
|---|---|---|
| ud | `ead316498f6e8a4c036ef1e33fb2dd1092c0ef48` | tex/intro.tex, tex/p000.tex, ud.sty, selected parallels |
| urantia-uversa-press | `f2f940f0d2ac324ce7d2c399af50d292613ccc5d` | tex/p000.tex, including both fnc readings |
| urantia-study-edition | `0a1f0555c476ad447f27c8a585b7dfe74cd77baa` | tex/p000.tex, later witness to the stated basis |
| index | `2b0dbe9b5a48dd2b92d1273c2c3cb07c2089da13` | tex/idx-*.tex |
| ubsite | `faeff65ed2b8db76bc158dcddcb186e40375398b` | data/study/000.toml, data/srt/considerations.html, tests/known-tr-numbering.tsv |

## 2026-12-18 · Terminology follow-up

Tigran chose «смерть во плоти» for *mortal death*. All seven translated occurrences
were revised against ud `a108923` and Uversa Press `f2f940f`. The [review table](decisions.md)
lists each edit and the ten occurrences still to translate. The glossary now includes
the seven examples. The bilingual check and six-paper XeLaTeX proof passed.
Tigran approved all seven edits. Commit `274bc78` is on local `main`.

## 2026-12-18 · Foreword 0:8.9

Tigran approved the revised verb and placement of the closing dash. Commit `1d5362a`
is on local `main`. The bilingual check and XeLaTeX proof passed.

## 2026-12-18 · Foreword variants

Tigran chose the Uversa Press running text. Revised 0:1.24 and its note, and added
a separate note at 0:4.3 against press `f2f940f`. There are now 60 Foreword notes.
Tigran approved both edits. Commit `4efe79a` is on local and GitHub `main`.
The [apparatus decision](decisions.md) leaves full SRT Committee explanations
in English on ubsite.
The bilingual check passed. A three-pass proof with
`make LIST="p000 quiz"` resolved the Hartshorne citation. The two affected pages
are in `var/codex/foreword-variants.pdf`.

## 2026-12-18 · Foreword study notes

Follow the [source decision](decisions.md) giving precedence to ubsite’s English
text and study notes. Removed the etymology at 0:5.10 and translated the pointer
at 0:5.11 from ubsite `bda9997`. Both paragraphs retain their running text.
The link to 103:8.6 stays in place pending inclusion of Paper 103. The bilingual
check and three-pass proof passed. Tigran approved both notes and the corrections
at 0:1.15, 0:1.17 and 0:5.12. Pushed all five changes in `d59363d`, followed
by the message-only handoff `1ff1c1a` for the ubsite agent. The site changes are
that agent’s responsibility. Check the local fast-forward before resuming.

## 2026-12-18 · Batch 2 · Paper 1

Foreword review closed for this phase. Local `main` and the local tracking ref
`origin/main` agree at `d437fd0`, including the Foreword handoff. Reviewed
**1:0.1–1:7.9**, title, author, headings, colophon and bibliography. See the
[paper record](papers/001.md), [style guide](style.md#practice-in-paper-1)
and [pending items 5–13](questions.md#paper-1). Added 288 observations across
all 70 paragraphs. With 1:3.7 already represented, Paper 1 has 289 of the
652 glossary rows. No Russian source edits, approvals of new proposals,
commits or publication in this batch.

Compared 29 Russian notes individually with 45 live English notes, no dropped
entries and no press variants. Private review in `var/codex/p001.html`.
`var/codex/p001/notes.tsv` records English anchors, origin IDs and content
digests, including the 11 additions with origin `none`. Recheck before translation.
The text and the notes of Paper 1 still await any approved revisions.

| Checkout | Revision | Evidence |
|---|---|---|
| ud | `d437fd04a1127a9234a6f96dcc5f155a0f3393f2` | tex/p001.tex, intro, paper titles, ud.tex, ud.sty, parallels and history of `5446352`. Survey files remain untracked. |
| urantia-uversa-press-claude | `f2f940f0d2ac324ce7d2c399af50d292613ccc5d` | Paper 1 and cited parallels through 181:1.8 |
| urantia-study-edition | `0a1f0555c476ad447f27c8a585b7dfe74cd77baa` | Paper 1 and 93:2.7 |
| index | `cc7603f97cc3f05c0393dc467a2e571727fefd12` | tex/idx-*.tex |
| ubsite | `d5e6ddf3cb4ef33c504c74a04362bee0ca85873c` | data/study/001.toml, SRT, KJV, Synodal documentation, study and translation importers, known-tr-bibrefs and known-tr-numbering. |
| russian-synodal-bible | `96040087fff7c7f06c5f69df8af9ee4ba24ddaf2` | Seventh edition for comparison. The 2008 text below controls the survey. |

The 2008 fifth edition in `../rsbu-import/tex` has no Git metadata.
SHA-256 of the concatenated .tex files in order title, Neh, 1Sa, 2Ki, Deu,
Psa, Isa, Mat, Joh, 1Ti, Act, Job, Exo, 1Co, Ecc, Rom, Jam, Mar, Rev is
`fa9e2baa11482ef0b0dbb5a6b85c2a48f0cf88374b033cfadff3f474eb5b95d5`.

The bilingual checker now strips press tracking and color commands. It passed,
as did the separate 70-position alignment, blank, grouping, emphasis, script,
note-anchor and whitespace checks. Press alone starts a group at 1:2.4.
The incorrect 92:3.7 in the Russian note at 1:2.3 matches its own target,
so neither ubsite exceptions file flags it. Both English witnesses have the
quotation at 93:2.7. Paper 93 is outside the PDF. A three-pass proof of the
unchanged text in a fresh copy with `make LIST="p001 quiz"` confirmed the printed
reference and Hebrew order. Five lines in Paper 1 exceed the measure by less
than 0.7 pt. A separate 127.7 pt warning occurs at the end of the document
after the quiz. Checked the private preview in Chrome at two widths.

## 2026-12-22 · Paper 1 review

Tigran approved [items 5–6 and 8–13](decisions.md) at 1:2.2–3, 1:3.3,
1:5.8, 1:5.15–16, 1:6.8 and 1:7.4–5. Only [item 7](questions.md#paper-1)
at 1:3.6 remains open. See [additional parallels](papers/001.md) at 7:5.4,
108:4.2, 108:6.3 and 110:7.1. The original HTML preview predates these fixes.

The source revisions for ud, press, British, index and ubsite are unchanged
from Batch 2 above. Rechecked F25 and the 2008 `../rsbu-import/tex/Isa.tex`.
F26 remains for the study-note pass. Neither ubsite exception list has an
entry for the corrected Monitor reference. Check the link when Paper 93 is included.

Commit `5f687fb000dd7f7426c12034e435ff05f9e9f845` contains only `tex/p001.tex`.
This checkout’s Git metadata was read-only. Committed in a local clone of
`d437fd0`, verified `var/codex/p001-5f687fb.bundle` and tested the fast-forward
in a second clone with identical edits. At handoff this checkout still has
`d437fd0` and the edits in the working tree. No push or publication.

Checked 653 bilingual entries, including 290 for Paper 1, all 70 positions,
grouping, emphasis, scripts, all 45 English note anchors and whitespace.
The three-pass proof with `make LIST="p001 quiz"` shows 93:2.7 on page 9
and Isaiah 63:9 on page 22. The previous minor overflows in Paper 1 and
the end-of-document warning remain. Pages 1–29 are in
`var/codex/p001-5f687fb.pdf`.

## 2026-12-22 · Paper 1 review complete

Tigran approved [item 7](questions.md#paper-1) at 1:3.6. Pushed `5f687fb` and
`d210f74` to GitHub `main` and verified the remote tip. Only `tex/p001.tex`
changed. This checkout had advanced to `5f687fb`. Its Git metadata remained
read-only, so the final commit was made in a fresh clone. The working file
here matches `d210f74`. Check the local fast-forward before resuming.

Press, British and ubsite sources remain at the Batch 2 revisions. Checked
654 bilingual entries, 70 positions, grouping, scripts, 45 note anchors and
whitespace. A three-pass proof with `make LIST="p001 quiz"` confirms the
wording on page 13 of `var/codex/p001-d210f74.pdf`. No new overflows.

## 2026-12-22 · Editorial method and records

The local checkout and GitHub reached `d210f74` before this documentation
review. Tigran requested that the full [editorial method](../AGENTS.md) and
the supporting records in `translation/` enter version control in separate
commits. The earlier references to private proofs and inventories document
the original reviews. The method and decisions can be read independently
of those files. No further Russian passages were edited.

## Next batch

Study **Paper 2** from 2:0.1. Include title, author, headings, notes and colophon.
Revisit 2:4.3 from 0:1.15 and 2:6.8 from 1:7.3. Compare *justice*, *mercy* and
*goodness* with 0:1.17 and 1:4.4–5, and *apparently* with 1:7.4. Record new
evidence, variants, doubts, proposed notes, decisions, revisions and next passage.

Continue in batches of one or two through 40, then the translated portions of 41, 43,
195 and 196. Include Russian titles, headings and author designations in otherwise
untranslated papers during consolidation. Test the guide on withheld passages across
genres before drafting 41:4.1–7, «Плотность Солнца», including 41:4.4.
