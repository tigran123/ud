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

## 2026-12-22 · Batch 3 · Paper 2

Reviewed **2:0.1–2:7.13**, title, author, seven headings, colophon, bibliography
and all notes. See the [paper record](papers/002.md), [style evidence](style.md#practice-in-paper-2)
and [25 pending items, 14–38](questions.md#paper-2). Confirmed the cross-reference
from 0:1.15 to 2:4.3 and the parallel between 1:7.3 and 2:6.8. Added 273
observations from all 66 paragraphs, bringing the glossary to 927. Compared
13 Russian notes with 29 current English notes, no dropped entries and no
press variants. Both SRT proposals were rejected. No changes to the Russian
master, approvals of the proposals, commits, pushes or publication in this batch.

| Source | Revision | Material |
|---|---|---|
| ud | `7bab026ac9ae07a361a91135aebf45411badc061` | Clean at start, includes methodology and records. Paper 2 and cited Russian parallels. |
| urantia-uversa-press-claude | `f2f940f0d2ac324ce7d2c399af50d292613ccc5d` | Paper 2, parallels including 54:3.2, 96:6.4, 109:6.2, 131:10.7, 142:3.22 and 180:5.2 |
| urantia-study-edition | `0a1f0555c476ad447f27c8a585b7dfe74cd77baa` | Paper 2, historical comparison |
| index | `cc7603f97cc3f05c0393dc467a2e571727fefd12` | Entries in tex/idx-*.tex |
| ubsite | `d5e6ddf3cb4ef33c504c74a04362bee0ca85873c` | data/study/002.toml, SRT, KJV, Block manifest and downstream exception lists |

No relevant local edits in the sibling sources. Block’s local chart
`data/block/002.pdf`, p. 20, matches its manifest SHA-256
`669634b41ef72aa4e8a472c1ea8c8d38fb4409b043c70c87369f1ebc09e41160`.
The eight references in F5a agree with the chart despite the count in
the review comment. No change to ubsite.

For the 2008 edition in `../rsbu-import/tex/`, SHA-256 of concatenated
.tex files in order 1Co, 1Jo, 1Ki, 1Pe, 1Ti, 2Ch, 2Co, 2Pe, Act, Ecc, Eph,
Exo, Eze, Gal, Heb, Isa, Jam, Jer, Job, Joh, Lam, Mal, Mat, Oba, Psa, Rev,
Rom, title is `4d27e97da5034b81aab8e70e96f03c1711e1e4284d791f0264305f4de4f971f0`.

Checked bilingual forms, alignment in all three witnesses, blanks, grouping,
emphasis, scripts, accents, all English anchors, note targets and whitespace.
The printed 96:6.4 is correct. Its Russian target is blank and outside the
present PDF. Recheck when Paper 96 is included. A three-pass proof in a fresh
copy with `make LIST="p002 quiz"` has no overfull lines in Paper 2. The
existing 127.7 pt warning after the quiz remains. Private proof pages 1–27
are in `var/codex/p002.pdf`. The private parallel review `var/codex/p002.html`
was tested at 375 and 1390 px. It includes the 54 biblical comparisons,
the English sources and all open items. The private tables in `var/codex/p002/`
record note anchors, origins and digests in `notes.tsv` and biblical witnesses
in `bible.tsv`. Recheck live sources before translating the notes.

## 2026-12-22 · Paper 2 · first approvals

Tigran approved [items 14–18](decisions.md). Starting from ud `7bab026`,
changed only 2:0.3, the note at 2:1.1, 2:1.3, 2:1.7 and 2:7.10. Pushed
`9455c17b99a87d2bcd387464df6dbdce0e369f59` from a fresh clone and verified
GitHub `main`. The shared checkout had read-only Git metadata. Its working
file matches the commit. Check local branch status before resuming.

Press and British sources are unchanged. At ubsite `73b3215` the Paper 2
study file and KJV are unchanged from `d5e6ddf`. All 927 bilingual observations,
66 positions, 22 group starts, 29 English anchors, emphasis, stress, scripts,
references and whitespace passed. The three-pass proof shows the new wording
in `var/codex/p002-9455c17.pdf`. Only the existing warning after the quiz
remains. The survey records remain local.

## 2026-12-23 · Paper 2 · second reading and items 19–43

Claude (Fable 5.2) took over the review from Astra. Read the method, all records,
the translator’s introduction and **2:0.1–2:7.13** again in parallel with
Uversa Press. Local `main` and GitHub agreed at `9455c17`. Astra’s Paper 2
records were still uncommitted in the working tree. They remain so and now
include this update.

Tigran ruled on [items 19–43](decisions.md). Item 37 was declined and the
rest approved, including the pair at 2:2.7 and the new items 39–43 from the
second reading. Twenty paragraphs of `tex/p002.tex` changed. Item 43 also
removed one comma each at 3:2.7, 5:6.13, 9:7.3, 11:5.1, 11:6.3, 12:6.7 and
21:6.2. Committed and pushed with the Paper 3 batch below.

| Source | Revision | Material |
|---|---|---|
| ud | `9455c17b99a87d2bcd387464df6dbdce0e369f59` and the working tree | Paper 2, intro, parallels in Papers 0–43 |
| urantia-uversa-press-claude | `f2f940f0d2ac324ce7d2c399af50d292613ccc5d` | Paper 2 and all aligned paragraphs of Papers 0–43, 195 and 196 |
| urantia-study-edition | `0a1f0555c476ad447f27c8a585b7dfe74cd77baa` | Not reread |
| index | `cc7603f97cc3f05c0393dc467a2e571727fefd12` | Not reread |
| ubsite | `73b32150e7fc54d3534360ab00acda608219b0e3` | `data/study/002.toml` unchanged since `73b3215` |

The 2008 Synodal files have the digest recorded for Batch 3. Read Galatians 6:7,
James 1:17 and Malachi 3:6 there.

**Checks.** The bilingual checker passes with 937 observations and 172 Foreword
positions. Fourteen glossary rows follow the new wording and ten record new
choices. Paper 2 has 66 positions and no blanks. `git diff --check` is clean.
A three-pass proof with `make LIST="p002 p003 p005 p009 p011 p012 p021 quiz"`
in a fresh copy of `9455c17` plus the seven edited papers gives 275 pages.
Its 17 overfull lines are identical to those of the unedited text built the
same way. The italic phrases are on page 10 and the revised Galatians note
on page 11 of `var/codex/p002-items-19-43.pdf`.

**Checker.** The verse pattern in `check.py` now accepts `\pc[0.5]` and
`\pcman[0.5]`, which start 30 press paragraphs in Papers 17, 20, 99, 104,
118, 128 and 184. The ordered references of ud and the press then agree in
every paper except three untranslated ones. ud divides 48:6 into 37 positions
against 26, 122:9 into 28 against 5, 144:3 into 23 against 13 and 144:5 into
102 against 2. Settle the numbering when those papers are translated.
Compare `../ubsite/tests/known-tr-numbering.tsv`.

**Extent.** Papers 0–40 are complete. Paper 41 runs to 41:3.10 and Paper 43
to 43:7.5. Papers 195 and 196 have 195:0.1–3 and 196:0.1–4. Every other
paper has the placeholder «Бла-бла...» at its first position, which the
parser counts as text.

**Scope.** From Paper 3 onward raise only verifiable errors and strong doubts.
See the [decision](decisions.md) and section 6 of the method.

## 2026-12-23 · Batch 4 · Paper 3

Read **3:0.1–3:6.9**, title, author, six headings, colophon and notes in
parallel with Uversa Press `f2f940f`, with ud at `9455c17` plus the pending
Paper 2 edits. See the [paper record](papers/003.md) and
[items 44–54](questions.md#paper-3). Nine items concern Paper 3. Item 53
extends the comma rule of item 43 to four more places and item 54 lists
three slips in Papers 11 and 19 found by a mechanical sweep of Papers 0–43.
Tigran approved all of them except item 50, which he declined. Sixteen
paragraphs of Paper 3 changed, besides 5:1.9, 11:5.6, 19:4.6, 19:5.6 and 41:0.2.

On Tigran’s instruction the approved wording was committed directly in this
checkout and pushed to GitHub `main`, where the tip was verified at
`40b035d38b48d2d8a3fe6f3a188faf5a70de7a00`.

| Commit | Content |
|---|---|
| `32903cb` | Paper 2, items 19–36 and 38–43, twenty paragraphs |
| `0baae25` | Paper 3, items 43–49 and 51–53, sixteen paragraphs |
| `40b035d` | Commas and slips in Papers 5, 9, 11, 12, 19, 21 and 41, items 43, 53 and 54 |

A three-pass proof of the nine edited papers with the quiz in a fresh copy
gives 313 pages and no errors. Its 22 overfull lines are identical to those
of the unedited text built the same way. Private proof in
`var/codex/p002-p003-items-19-54.pdf`. The records, the checker fix and the
concordance follow in separate commits.

All 68 positions align and none is blank. Press alone starts a group at
3:2.12 and 3:5.6. Thirteen Russian notes stand beside 32 live English notes
at ubsite `73b3215`, last changed in `aa1b9f7`. The four cross-references
in the note at 3:2.3 are correct. The biblical quotations were read against
the English only, except Psalm 102:14 in the 2008 Synodal text. The English
notes and the remaining biblical comparisons belong to the note pass.

Added 41 glossary rows for the terms examined, including the parallels at
4:1.2, 22:3.4, 23:2.21 and 35:2.3–8. The checker passes with 978 observations.
Tigran left the form of the vocabulary to Claude. From this paper the
aligned paragraphs are searched with `translation/concord.py` and the
glossary keeps examined terms only. See the [decision](decisions.md).

The sweep looked for tripled letters, a rare word differing from a frequent
one by a doubled or swapped letter, mixed Cyrillic and Latin, repeated words
and stray spaces before punctuation. It cannot find errors of agreement.

## 2026-12-23 · Batch 5 · Paper 4

Read **4:0.1–4:5.8**, title, author, five headings, colophon and notes in
parallel with Uversa Press `f2f940f`, with ud at `7519440`. See the
[paper record](papers/004.md) and [items 55–59](questions.md#paper-4).
Item 57 also covers 12:6.7. Tigran approved all five. Six paragraphs of
Paper 4 and 12:6.7 changed in `c18b7b2`.

All 47 positions align and none is blank. Group starts agree. Seven Russian
notes stand beside 27 live English notes at ubsite `73b3215`, last changed
in `aa1b9f7`. The three notes on coined words agree with the English ones.
The biblical quotations were read against the English only. Added 24
glossary rows for the terms examined. The checker passes with 1002
observations. A three-pass proof of Papers 4 and 12 with the quiz gives
155 pages, no errors and the same six overfull lines as the unedited text.
Private proof in `var/codex/p004-items-55-59.pdf`.

## Next batch

**State at the end of 2026-12-23.** Papers 0–4 are surveyed and every item
through 59 is ruled on. Nothing is open. GitHub `main` is at `7519440`.
The Paper 4 commits are local only. Tigran has not yet asked for them to be
pushed. Ask him before pushing.

The next survey starts with **Paper 5, 5:0.1**. He asked to resume there in
a new session. Revisit *bestowal* at 5:5.1, «посвящению Настройщиков», and
5:5.5, «дар Настройщиков», in the light of items 28 and 49.

**Working order for a paper.** Run `python3 translation/parallel.py N` and
read every paragraph. Test each doubtful word with `translation/concord.py`
before raising it. Give Tigran only verifiable errors and strong doubts,
each as the present wording, the proposed wording and one line of reason.
He rules by item number. Apply the approved wording, update the glossary
rows that cite changed forms, run the checker, build a proof in a fresh
copy and compare its overfull lines with a build of the unedited text.
Commit the Russian text separately from the records. The mechanical sweep
for tripled and doubled letters, mixed alphabets, repeated words and stray
spaces already covers Papers 0–43, 195 and 196.

Continue in batches of one or two through 40, then the translated portions of 41, 43,
195 and 196. Include Russian titles, headings and author designations in otherwise
untranslated papers during consolidation. Test the guide on withheld passages across
genres before drafting 41:4.1–7, «Плотность Солнца», including 41:4.4.
