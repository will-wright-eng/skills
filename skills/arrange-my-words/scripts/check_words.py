#!/usr/bin/env python3
"""Mark draft wording that can't be traced to the author's source words."""

import re
import sys
from pathlib import Path

MIN_RUN = 3
FILLERS = {"um", "uh", "er", "ah", "hmm"}
WORD = re.compile(r"[^\W_]+(?:'[^\W_]+)*")


def normalize(text):
    return text.replace("\u2019", "'").replace("\u2018", "'")


def words(text):
    return [w for w in WORD.findall(normalize(text).lower()) if w not in FILLERS]


def split_draft(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", normalize(text), flags=re.S)
    text = re.sub(r"<!--.*?-->|\{/\*.*?\*/\}", "\n\n", text, flags=re.S)
    text = re.sub(r"^(```|~~~).*?^\1[^\n]*$", "", text, flags=re.S | re.M)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    headings = re.findall(r"^#{1,6} +(.+)$", text, flags=re.M)
    text = re.sub(r"^#{1,6} .*$", "", text, flags=re.M)
    sentences = re.split(r"(?<=[.!?])\s+|\n\s*\n", text)
    return headings, [" ".join(s.split()) for s in sentences if words(s)]


def untraced(tokens, index, source):
    marked, i = set(), 0
    while i < len(tokens):
        best = 0
        for start in index.get(tuple(tokens[i : i + MIN_RUN]), ()):
            n = MIN_RUN
            while tokens[i + n : i + n + 1] and tokens[i + n] == source[start + n]:
                n += 1
            best = max(best, n)
        if not best:
            marked.add(i)
        i += best or 1
    return marked


def mark(sentence, marked):
    position = -1

    def replace(match):
        nonlocal position
        if match.group().lower() in FILLERS:
            return match.group()
        position += 1
        return f"[[{match.group()}]]" if position in marked else match.group()

    return WORD.sub(replace, sentence).replace("]] [[", " ")


def main():
    if len(sys.argv) < 3:
        sys.exit("usage: check_words.py <draft.md> <words-file> [more-words-files...]")
    draft, *sources = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]

    source = []
    for text in sources:
        source += words(text) + [None]
    index = {}
    for i in range(len(source) - MIN_RUN + 1):
        index.setdefault(tuple(source[i : i + MIN_RUN]), []).append(i)

    headings, sentences = split_draft(draft)
    padded = " ".join(w or "\n" for w in source)
    flagged = []
    for sentence in sentences:
        tokens = words(sentence)
        if len(tokens) < MIN_RUN:
            found = f" {' '.join(tokens)} " in f" {padded} "
            marked = set() if found else set(range(len(tokens)))
        else:
            marked = untraced(tokens, index, source)
        if marked:
            flagged.append(mark(sentence, marked))

    print("Headings (editor's):")
    print("\n".join(f"  {h}" for h in headings) or "  none")
    print(f"\n{len(flagged)} of {len(sentences)} sentences have untraced wording")
    print("\n".join(f"  - {s}" for s in flagged))
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
