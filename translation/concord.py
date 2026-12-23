"""Show every aligned paragraph in which a phrase occurs, English beside Russian."""
import argparse
import re
from pathlib import Path

from check import verses

HERE = Path(__file__).resolve().parent
PLACEHOLDER = "Бла-бла"


def papers(spec):
    """Expand 0-43,195 into paper numbers."""
    for part in spec.split(","):
        first, _, last = part.partition("-")
        yield from range(int(first), int(last or first) + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pattern", help="regular expression, case ignored")
    parser.add_argument("-r", "--russian", action="store_true", help="search the Russian side")
    parser.add_argument("-e", "--expect", help="expression expected on the other side; marks each hit + or -")
    parser.add_argument("-p", "--papers", default="0-196", help="e.g. 0-43,195 (default all)")
    parser.add_argument("-c", "--context", type=int, default=100, help="characters around a match")
    parser.add_argument("-f", "--full", action="store_true", help="print the whole paragraph on the other side")
    parser.add_argument("-l", "--list", action="store_true", help="references only")
    parser.add_argument("--press", type=Path, default=HERE.parent.parent / "urantia-uversa-press-claude",
                        help="Uversa Press checkout")
    args = parser.parse_args()
    pattern = re.compile(args.pattern, re.I)
    expect = re.compile(args.expect, re.I) if args.expect else None
    hits = met = 0
    for paper in papers(args.papers):
        try:
            ru, en = verses(HERE.parent, paper), verses(args.press, paper)
        except FileNotFoundError:
            continue
        for ref, russian in ru.items():
            english = en.get(ref, "")
            if not russian or not english or russian.startswith(PLACEHOLDER):
                continue  # only translated paragraphs carry evidence of usage
            here, there = (russian, english) if args.russian else (english, russian)
            for match in pattern.finditer(here):
                hits += 1
                mark = ""
                if expect:
                    found = bool(expect.search(there))
                    met += found
                    mark = "+ " if found else "- "
                if args.list:
                    print(f"{mark}{ref}")
                    continue
                c = args.context
                print(f"{mark}[{ref}] …{here[max(0, match.start() - c):match.start()]}"
                      f"«{match[0]}»{here[match.end():match.end() + c]}…")
                if args.full:
                    print(f"    {there}")
                else:  # sentences keep their order, so look at the same relative position
                    centre = int(len(there) * (match.start() + match.end()) / 2 / len(here))
                    print(f"    …{there[max(0, centre - 3 * c):centre + 3 * c]}…")
    print(f"{hits} matches" + (f", {met} with the expected wording" if expect else ""))


if __name__ == "__main__":
    main()
