"""Typographic quotes for every public page.

Run last, after seo_head.py: python -I tools/typo_quotes.py
Turns a straight apostrophe inside a word into a curly one, and paired straight double quotes in
visible text into curly ones. It touches text only: never tags, attributes, scripts, styles,
code or form text, so links, data attributes and the page's structured data are not changed.
Safe to run twice; the second run changes nothing.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "public"
SKIP_TAGS = ("script", "style", "pre", "code", "textarea")


def typo(text: str) -> str:
    text = re.sub(r"(?<=\w)'(?=\w)", "’", text)
    text = re.sub(r"(?<=s)'(?=[\s.,;:!?)])", "’", text)
    if text.count('"') >= 2 and text.count('"') % 2 == 0:
        n = [0]

        def q(_m):
            n[0] += 1
            return "“" if n[0] % 2 == 1 else "”"

        text = re.sub(r'"', q, text)
    return text


def convert(html: str) -> str:
    out, skip = [], None
    for part in re.split(r"(<[^>]+>)", html):
        if part.startswith("<"):
            m = re.match(r"<\s*(/?)\s*(%s)\b" % "|".join(SKIP_TAGS), part, re.I)
            if m:
                skip = None if m.group(1) else m.group(2).lower()
            out.append(part)
        else:
            out.append(part if skip else typo(part))
    return "".join(out)


def main() -> int:
    changed = 0
    for f in sorted(ROOT.rglob("*.html")):
        src = f.read_text(encoding="utf-8")
        new = convert(src)
        if new != src:
            f.write_text(new, encoding="utf-8")
            changed += 1
    print(f"typo_quotes: {changed} files changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
