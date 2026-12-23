"""Print a paper for parallel reading: each English paragraph above the Russian TeX source."""
import argparse
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEADING = ("\\upaper", "\\uminitoc", "\\author", "\\usection")
LAYOUT = re.compile(r"\\(?:trackman|track|squeezepar)\[[^]]*\]")


def source(root, paper):
    """Verses with their notes and markup, and headings, in file order."""
    result = {}
    for line in (root / "tex" / f"p{paper:03}.tex").read_text(encoding="utf-8").splitlines():
        if match := re.match(rf"(.*?)\\vs p{paper:03} (\d+):(\d+)\s+(.*)", line):
            result[f"{paper}:{match[2]}.{match[3]}"] = (match[1] + match[4]).replace(r"\hyp{}", "-")
        elif line.startswith(HEADING):
            result[f"heading {len(result)}"] = line
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=int)
    parser.add_argument("--press", type=Path, default=HERE.parent.parent / "urantia-uversa-press-claude",
                        help="Uversa Press checkout")
    args = parser.parse_args()
    russian, english = source(HERE.parent, args.paper), source(args.press, args.paper)
    for ref, text in english.items():
        if ref.startswith("heading"):
            print(f"EN {text}")
    print()
    for ref, text in russian.items():
        if ref.startswith("heading"):
            print(f"RU {text}\n")
        else:
            print(f"[{ref}] EN: {LAYOUT.sub('', english.get(ref, '— no such position in the press —'))}")
            print(f"[{ref}] RU: {text}\n")
    print("Only in the press:", [ref for ref in english if ref not in russian and not ref.startswith("heading")])


if __name__ == "__main__":
    main()
