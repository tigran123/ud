# Рабочие материалы к «Урантийским документам»

The [editorial method](../AGENTS.md) explains how to study the existing Russian
edition, assess a proposed change, translate new sections and verify the result.
[ud #10](https://github.com/tigran123/ud/issues/10) tracks completion.

| Record | What it tells you |
|---|---|
| [Progress](progress.md) | Reviewed passages, revisions, checks, outstanding work and next passage |
| [Questions](questions.md) | Numbered proposals for Tigran and their status |
| [Decisions](decisions.md) | Tigran’s rulings, their scope and the changes made |
| [Style](style.md) | The translator’s stated conventions and observed practice |
| [Paper records](papers/) | Section readings, parallels, edition differences and individual notes. See the [Foreword](papers/000.md) and [Paper 1](papers/001.md). |
| [Glossary](glossary.tsv) | Attested English and Russian forms in context |

## Using the glossary

[glossary.tsv](glossary.tsv) is UTF-8, one observation per line, with literal tabs and no quoting.
Search either language, e.g. `rg -i 'power|мощь|могущество' translation/glossary.tsv`.
Read all matching senses. Each record supplies

- `english` — words as printed, including case and number, with TeX formatting removed
- `russian` — a lookup form, often restored to nominative or infinitive
- `sense` — the local meaning or role
- `ref` — the supporting paragraph in paper:section.paragraph notation
- `form` — the Russian wording actually present, with case and inflection preserved
- `stress` — explicit accent evidence only, including cited notes. A blank leaves stress open
- `usage` — related expressions, alternate readings and qualifications where relevant
- `status` — `observed` for source evidence. Keep proposed changes in questions.md and rulings in decisions.md.

Run from the ud root with Python 3.9 or later (standard library only).

```sh
python3 translation/check.py
python3 translation/check.py --press /path/to/urantia-uversa-press
```

The first command tests the cited Russian forms. The second also tests the English phrases and
Foreword order, including the acknowledgment heading. Both read local worktrees. The checker
understands the one-line verses and markup encountered so far. It excludes footnotes and layout
alternatives. A match establishes presence within a paragraph. Sense, correspondence, stress,
headword reconstruction and cross-references still need editorial review.
