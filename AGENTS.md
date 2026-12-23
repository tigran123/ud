# Урантийские документы · ud

This is Tigran Aivazian’s Russian edition of the Urantia Papers and its XeLaTeX
source. [ud #10](https://github.com/tigran123/ud/issues/10) tracks completion
of the translation, study notes and 1955 readings.

**Editorial aim.** Preserve what the author says and how Tigran writes Russian.
Before proposing a change, explain what a reader could misunderstand, what the
sources establish, and where a choice of Russian expression remains. Tigran
decides the wording. A defensible existing reading is a reason to keep it.

This file describes the whole method. Keep changes to the method here, and
record evidence and rulings in `translation/`. A new reviewer should be able
to repeat the work from these files and the cited sources. Personal Codex
memory, previous chats, files under `~/.codex/` and private previews carry no
editorial authority. The old plan for closed ubsite #21 is historical.

## 1. Resume and establish the scope

1. Run `git status --short --branch` and `git log -3 --oneline`. Inspect local
   edits and untracked material before writing. Preserve work in progress.
2. Read [progress](translation/progress.md) for the phase, source revisions,
   last reviewed passage, deferred checks and next passage. Read
   [decisions](translation/decisions.md) and [questions](translation/questions.md)
   before reopening an issue or acting on a proposal. Keep item numbers and
   links stable while Tigran reviews them.
3. Consult the [style guide](translation/style.md), [glossary](translation/glossary.tsv)
   and the relevant records in `translation/papers/`. The [Foreword](translation/papers/000.md)
   and [Paper 1](translation/papers/001.md) are worked examples. Distinguish an
   observed precedent from a rule Tigran has approved. If a new instruction
   changes a ruling, record the change and its scope.
4. Work through the existing translation in batches of one or two papers.
   Cover the Foreword and Papers 1–40, then the translated portions of 41,
   43, 195 and 196. Include Russian titles, author designations and headings
   even in otherwise blank papers. Consolidate the evidence and test the
   style guide before drafting missing sections. Recheck the actual extent
   of translated text as work advances.

## 2. Establish the text and its sources

Use three digits in filenames. Check `../ubsite/sources.toml` for locations
and whether the site reads a worktree or a commit. Record the revision
actually read in each checkout and any relevant local edits. For an unversioned
source, identify the edition, files and a reproducible digest. Read sibling
sources without modifying them during the survey.

| Question | Source and use |
|---|---|
| What did Tigran write? | `tex/pNNN.tex`, including `\fnst`, and `tex/intro.tex` for his stated conventions. Check `tex/paper-titles.tex`, `ud.tex`, `ud.sty` and `ubook.sty` for titles, inclusion and rendering. |
| What English should the Russian convey? | Follow ubsite’s English text, supplied by Uversa Press in `../urantia-uversa-press-claude/tex/pNNN.tex`. Use the running reading. Inspect `\fnc` separately. Resolve any discrepancy in revision or import before calling it a translation error. |
| Why might ud differ? | The introduction identifies the British Study Edition as the historical basis. Compare `../urantia-study-edition/tex/pNNN.tex` where relevant. Its surviving revision may postdate the translation. |
| Where else is the concept defined or used? | Follow entries, subentries and cross-references in `../index/tex/idx-*.tex`. Read the passages themselves in English and, where translated, Russian. |
| Which study notes are current? | Follow `../ubsite/data/study/NNN.toml`, including sources, credits, review comments and reasons for removals. Current English text and reviewed notes take precedence over conflicting ud material. |
| Which 1955 differences belong in the apparatus? | Check the press readings against `../ubsite/data/srt/considerations.html`. Distinguish adopted readings from proposals the committee rejected. |
| What does the Bible passage say? | Check the English witness cited by the note, including `../ubsite/data/kjv/` for the KJV. Use the 2008 fifth Synodal edition in `../rsbu-import/tex/` for Russian biblical quotations. Identify any other edition used for comparison. |

Work on Russian prose, titles, original notes and editorial records in ud.
The site reads committed ud text. Keep private parallel reviews, proofs and
working extracts in `var/codex/`, outside commits and publication.

## 3. Read the paper in parallel

**Map the paper first.** Read the whole paper for its subject, speaker,
audience and sequence of arguments. Compare title, author, mini-contents,
headings, introduction, numbered lists, colophon, bibliography and notes.
Account for illustrations and headings that occupy a numbered position.
For example, the Russian heading «БЛАГОДАРНОСТЬ» accounts for 0:12.10.

**Align by reference.** One verse occupies one source line. `\vs p041 4:1`
means 41:4.1. `python3 translation/parallel.py 41` prints each English
paragraph above the Russian source with its notes and markup. Compare ordered references and section counts, checking for
duplicates, omissions, unexpected empty text and deliberate placeholders.
Separate running text from notes and layout for comparison, then return to
the original TeX to check grouping (`\pc`), emphasis, punctuation, stress
and note placement. Record differences in English editions and grouping
separately. A missing group marker before a list can reflect the edition used.

**Compare every paragraph, including those that seem straightforward.**
Read the adjacent paragraphs before settling the sense of a clause. For each
section record the argument, distinctions at risk and relevant references.
Use the following questions to test the reading.

- Who speaks, acts, receives, owns or experiences something? What does each
  pronoun, participle, relative clause or apposition refer to? Check agreement,
  case, tense, aspect, singular and plural. At 1:5.15 keep «души, которая
  стремится» together so that the soul is clearly the one who seeks.
- What is asserted, denied, restricted, conditional or merely possible? Check
  the scope of *only*, *all*, *any*, exceptions, degrees of certainty and
  double negatives. At 1:7.4 «по-видимому» preserves the qualification in
  *apparently law-limited*. At 0:10.1 both consequences are conditional.
- What changes if the proposed Russian is paraphrased back into English?
  Check for a lost distinction, added claim or reversal of cause and effect.
  At 1:7.5 «может помочь» suggests assistance, while *can effect* allows
  «может привести к».
- Does the Russian read naturally as a whole? Preserve deliberate repetition,
  parallel clauses, contrasts, images, shifts of voice and the author’s
  uncertainty. Check that moving a phrase for clarity preserves its scope.
  Do not recast passages solely to match English word order or personal taste.

## 4. Test terminology and Russian usage

1. Identify names, orders of beings, defined concepts, recurring arguments,
   scientific terms, biblical language and idioms. Search both directions.
   The translated paragraphs are the full record of Tigran’s usage.
   `python3 translation/concord.py 'patrol\w*'` prints each occurrence with
   the Russian beside it. Add `-r` to search the Russian, and `-e` with a
   second expression to mark the paragraphs that lack the expected wording.
   Allow for inflection, stress marks and compounds. Check the raw TeX for
   notes and markup, which the concordance leaves out. Then consult the
   glossary, e.g. `rg -i 'power|мощь|могущество' translation/glossary.tsv`.
2. Look for an explicit definition or translator’s gloss, then compare the
   same construction elsewhere, including passages beyond the current batch.
   Follow the index and search for counterexamples. Record the evidence
   each passage supplies. An English parallel in a blank Russian paper can
   settle a sense but cannot establish Tigran’s usage.
3. Match the sense, grammatical role and register. *Realization* can mean
   «реализация» of a potential (1:6.8) or «осознание» of a reality (1:7.5).
   Preserve technical relationships such as *supreme* and «Верховное
   Существо» while recording exceptions such as «высшее желание» (1:2.2).
   Frequency alone cannot settle a choice.
4. For a proposed general rule, inventory existing translations, distinct
   uses and future occurrences. Show the affected references before widening
   an edit. The ruling «смерть во плоти» for *mortal death* leaves *natural
   death* and *physical death* distinct. A local approval applies to its
   stated scope.
5. Keep [glossary.tsv](translation/glossary.tsv) for what a search cannot
   show: the terms examined for a question or ruling with their parallels,
   defined terms, distinct senses, exceptions and explicit stress. Papers
   0–2 were entered paragraph by paragraph. From Paper 3 the concordance
   supplies the remaining attestations. Each row is UTF-8 and tab-separated.
   In order, use `english` (printed phrase without TeX), `russian` (lookup
   form), `sense`, `ref`, `form` (actual inflected Russian), `stress` (only
   explicit evidence), `usage` (exceptions and parallels) and `status`
   (`observed`). Keep alternative senses visible. Update attestations when
   the master changes.

**Conventions to check in context**

- Respect the difference between «Введение» and «Предисловие». Preserve names,
  definition capitals, lower-case divine pronouns in prose, grammatical gender,
  ё and explicit accents. Distinguish «ты» for an individual from plural
  address and from the wording of a quotation. See 1:1.3, 1:1.6 and 1:5.16.
- Follow the introduction on metric distances and temperatures. Verify the
  original quantity, conversion and rounding. Preserve «мили Иерусема» and
  idioms such as «идти с кем-то вторую милю». Use compact forms for cumbersome
  figures, percentages and times, e.g. `345\,000`, `75\%`, `16:15`.
- Follow existing TeX for `\hyp{}`, `~---`, `<<…>>`, `\bibemph` and stress.
  Use a short bracketed English gloss when Russian obscures a distinction,
  as at 0:5.4. Keep bracketed colophons separate. Check Hebrew and Greek in
  the rendered proof and in logical reading order. At 1:1.6 and 1:7.6 the
  existing Hebrew word order in TeX accommodates the renderer and importer.

## 5. Review the annotations individually

**Study notes.** Inventory every Russian `\fnst` in reading order within its
paragraph. Read every English `[[note]]`, `[[dropped]]` and relevant
`[[source]]`. Check review coverage. Absence can mean the paper awaits review.
For each English note check that the words in `after` occur exactly once in
the paragraph named by `at`. Locate the corresponding Russian words. Identify
notes that share an anchor but discuss different things, overlap partly,
contradict one another or have no counterpart. Record the comparison and
what remains to translate. Count a note as transferred only after it has
actually been incorporated.

- Preserve the translator’s voice, including first-person remarks. Keep
  English editorial material, source quotations and new Russian explanations
  distinguishable. Check the reason in `why` before proposing a deletion.
  At 0:5.10 Tigran confirmed that the rejected derivation applied to the
  Russian note too. At 1:2.3 his independent gloss on *Monitor* stays.
- Use current wording, references, attribution, corrections and bibliography.
  Check `credit`, `corrects`, work keys, editions and page numbers. Verify
  both the printed label and the actual target of a reference against the
  passage. At 1:2.3 label and target agreed with one another but the quotation
  was at 93:2.7. Record future checks for links outside the present PDF.
- For each transferred note record the ubsite revision, `at`, `after`,
  `origin`, Russian anchor and SHA-256 of the parsed `tex` string encoded
  as UTF-8. Review labels such as F25 help locate the discussion. For
  `origin = "none"`, identify the addition by its paper, anchor, review
  label where available and digest. Before reuse, compare the live text,
  anchor, credit and sources again. A stable origin can survive a revision.

**Biblical quotations.** Compare the paper’s wording, the verse cited in
the English note and the 2008 Synodal text independently. Check numbering,
speaker, person, tense and adaptations. At 1:5.16 quote Isaiah 63:9 in the
note, explain the KJV opening in Russian and keep «Во всех ваших страданиях
он страдает» in the paper. Do not silently harmonize the three readings.

**1955 variants.** Use Uversa Press in the running text. Give the original
English 1955 wording and its Russian rendering in a note at the relevant
words. Explain briefly when the difference disappears in Russian. At 0:1.24
«остальных» belongs in the note. At 0:4.3 both *all of* and *all* give «все».
Leave the SRT Committee’s full explanations in English on ubsite. The English
study notes remain in scope for translation.

## 6. Explain and review each recommendation

Put evidence in `translation/papers/NNN.md` and give each proposal a stable
number in `translation/questions.md`. Group related items for reading while
keeping them independently decidable. For each item give Tigran enough
information to decide without reopening the sources.

**What to raise.** Bring Tigran verifiable errors and strong doubts about the
meaning. Keep stylistic alternatives and optional notes in the paper record
unless he asks for them. Propose the smallest change that restores the reading
and leave the rest of his sentence as it is. When the same construction recurs
across papers, ask for one ruling and list the affected references. Where a
translator’s note explains a reading, the reading is deliberate. At 3:6.4
Tigran confirmed «закону-Создателю» as his note explains it.

1. **Location and text.** Give the paragraph, a link to the Russian source,
   the relevant English and the current Russian in sufficient context.
2. **Problem and consequence.** Distinguish a verifiable error in grammar,
   reference or typography from an edition difference, an interpretive doubt,
   a stylistic alternative or a proposed note. State the reading at risk.
3. **Evidence and limits.** Cite the decisive parallels and explain what they
   establish. Include conflicting evidence, a defensible alternative or the
   case for leaving the passage alone when relevant. Say what remains uncertain.
4. **Proposed wording.** Show the exact Russian replacement in its sentence,
   preserving the rest. For a note give the anchor, text, provenance and any
   effect on existing notes. Identify other affected passages separately.
5. **Decision.** Leave the proposal open until Tigran rules. Preserve the
   rationale when closing it. Record the approved words, scope, exceptions
   and eventual commit in `translation/decisions.md`. Mark unresolved items
   explicitly. A request to consider an alternative leaves the text unchanged.

### Worked example · 1:3.6 · item 7

The English reads *the will of God abroad in the universes*. The earlier
«воле Бога, возвещаемой во вселенных» suggests proclamation. The surrounding
sentences describe contact through the Father’s fragments and the spirit
dwelling in mortal minds. At 108:4.2 the Adjusters *are* the will of God.
At 108:6.3 *abroad in the universe* occurs alongside the explanation of
God’s presence. Compare the spatial «по всей вселенной» at 4:1.9.

These parallels support a reading about presence and distribution. They
leave room for different Russian images. «Действующей» emphasizes activity,
and «простирающейся» suggests reach. Tigran proposed and approved
«…благодаря присутствию его фрагментированных сущностей — воли Бога,
разлитой по всем вселенным». The genitive «воли» places the phrase in
apposition to «сущностей». «Разлитой» conveys presence throughout the
universes. This decision concerns the expression here. Check other uses of
*abroad* in their own contexts.

## 7. Test the style guide and translate missing sections

After the survey, select already translated passages across philosophy,
science, narrative, celestial administration and devotional prose. Withhold
the Russian passages and any records that disclose their wording while
drafting from English. Then compare with Tigran’s prose for meaning, rhythm,
syntax, terms, register, emphasis and notes. Record where the guide failed
to predict his choices and refine it. Keep these trials private.

Begin new work with 41:4.1–7, «Плотность Солнца», including the reading at
41:4.4. Proceed in batches of one or two sections. Read the whole paper before
drafting. Retrieve definitions, parallels, decisions, notes and variants.
Draft independently from Uversa Press, revise for idiomatic Russian, then
check clause by clause against the English. If another Russian translation
helps with a difficult interpretation, identify it and explain the evidence
for the choice. Preserve existing translated portions of later papers.

Present the complete section in a private parallel preview, with headings,
notes, variants, sources and questions at their anchors. Identify the source
revisions and distinguish draft wording from existing text. Incorporate
Tigran’s corrections and recheck affected passages before committing.

## 8. Verify and hand off

Run from the ud root with Python 3.9 or later.

```sh
python3 translation/check.py --press ../urantia-uversa-press-claude
git diff --check
```

The [checker](translation/check.py) verifies the cited forms in both
languages and Foreword alignment including 0:12.10. A phrase match proves
its presence only. For later papers compare ordered references, blanks and
section counts separately as in §3. For example, change the paper number
below to repeat the comparison on another paper.

```sh
python3 -B - <<'PY'
from collections import Counter
from pathlib import Path
from translation.check import verses

paper = 1
ru = verses(Path("."), paper)
en = verses(Path("../urantia-uversa-press-claude"), paper)
for name, text in (("ru", ru), ("en", en)):
    print(name, "sections", Counter(ref.split(".")[0] for ref in text))
    print(name, "blanks", [ref for ref, body in text.items() if not body])
if not en or list(ru) != list(en):
    raise SystemExit("Check missing, extra or reordered positions")
PY
```

Inspect the raw source for any syntax the parser may have skipped. Compare
the blanks with the expected untranslated ranges. Check group starts, lists, emphasis,
mixed alphabets, changed names, stress, figures, units, quotations, notes,
references and bibliography. Inspect each changed source line. For changed
references or numbering consult `../ubsite/tests/known-tr-bibrefs.tsv` and
`../ubsite/tests/known-tr-numbering.tsv` for downstream dependencies.

For a XeLaTeX proof use a fresh working copy containing the intended edits.
Run e.g. `make DRAFT=1 LIST="p001"` for one pass or `make LIST="p001 quiz"`
for three passes including the bibliography check. The Makefile reuses
`select-book.tex` and does not track individual paper edits as prerequisites.
Inspect the affected pages, especially notes, long lines, script order and
links. Distinguish new defects, existing warnings and targets that cannot yet
be tested. Record any check that could not be completed.

After each batch update paper evidence, glossary, style guide where needed,
questions, decisions and progress. Record ranges, source revisions, checks,
outstanding issues, approval and commit status and next passage. Summarize
new evidence, doubtful choices and proposed notes for Tigran. Distinguish
survey completion from translation of the remaining annotations.

**Approval and publication.** Keep proposed corrections out of the Russian
master until Tigran rules. Obtain approval before each translation commit.
Commit only the approved passages with a short description and references.
Keep editorial documentation separate. Check the staged diff, including new
files, and run `git diff --cached --check`. Pushing and publication each
require separate instructions. Report what actually reached the local
branch, remote and published edition.
