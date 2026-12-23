"""Check glossary attestations against the one-line TeX verses in each master."""
import argparse
import csv
import re
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = "english russian sense ref form stress usage status".split()
# Uversa Press also starts a group with \pc[0.5] or \pcman[0.5], as at 17:0.2 and 20:0.2.
VERSE = re.compile(r"(?:\\pc(?:man)?(?:\[[^]]*\])?\s+)?\\vs p(\d+) (\d+):(\d+)\s+(.*)")


def body(text):
    """Keep the main reading only. A note quoting an alternative is not evidence."""
    for match in reversed(list(re.finditer(r"\\(?:fnst|fnc|tunemarkup)\{", text))):
        end = match.end() - 1
        for _ in range(2 if match[0].startswith(r"\tunemarkup") else 1):
            if text[end:end+1] != "{":
                raise ValueError(f"missing argument after {match[0]}")
            depth = 1
            end += 1
            while depth:
                if end == len(text):
                    raise ValueError(f"unclosed argument of {match[0]}")
                depth += (text[end] == "{") - (text[end] == "}")
                end += 1
        text = text[:match.start()] + text[end:]
    text = text.replace(r"\hyp{}", "-").replace(r"\-", "").replace(r"\'", "")
    text = re.sub(r"\\(?:li|ublistelem|textcolor)\{[^}]*\}|\\(?:trackman|track|squeezepar)\[[^]]*\]", "", text)
    text = re.sub(r"\\(?:pc|bibemph|bibnobreakspace)\b|[{}]", "", text)
    return " ".join(text.replace("~", " ").split())


@lru_cache(None)
def verses(root, paper):
    path = root / "tex" / f"p{paper:03}.tex"
    result = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if paper == 0 and line == r"\usection{БЛАГОДАРНОСТЬ}":
            ref, text = "0:12.10", "БЛАГОДАРНОСТЬ"
        elif match := VERSE.fullmatch(line):
            ref = f"{int(match[1])}:{match[2]}.{match[3]}"
            text = match[4]
        else:
            continue
        if ref in result or not ref.startswith(f"{paper}:"):
            raise ValueError(f"{path}: duplicate or misplaced {ref}")
        result[ref] = body(text)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--press", type=Path, help="also check English in this Uversa Press checkout")
    args = parser.parse_args()
    sources = {"form": HERE.parent}
    if args.press:
        sources["english"] = args.press
    seen = set()
    errors = []
    with (HERE / "glossary.tsv").open(encoding="utf-8", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        if rows.fieldnames != FIELDS:
            raise SystemExit("Unexpected glossary columns")
        for row in rows:
            ref = row["ref"]
            if (None in row or not all(row[k] for k in ("english", "russian", "sense", "form"))
                    or row["status"] != "observed" or not re.fullmatch(r"\d+:\d+\.\d+", ref or "")):
                errors.append(f"line {rows.line_num}: invalid observation")
                continue
            key = (ref, row["english"], row["form"])
            if key in seen:
                errors.append(f"line {rows.line_num}: duplicate {key}")
            seen.add(key)
            for column, root in sources.items():
                text = verses(root, int(ref.split(":")[0])).get(ref, "")
                if not re.search(r"(?<!\w)" + re.escape(row[column]) + r"(?!\w)", text):
                    errors.append(f"line {rows.line_num}: {ref} missing {column} {row[column]!r}")
    if args.press:
        ru, en = (verses(root, 0) for root in sources.values())
        if not ru or list(ru) != list(en) or not all(ru.values()) or not all(en.values()):
            errors.append("Foreword alignment differs or contains empty text")
    if errors or not seen:
        raise SystemExit("\n".join(errors) or "Empty glossary")
    print(f"{len(seen)} observations checked ({', '.join(sources)})")
    if args.press:
        print(f"{len(ru)} Foreword positions aligned, including 0:12.10")


if __name__ == "__main__":
    main()
