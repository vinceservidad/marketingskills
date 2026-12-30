#!/usr/bin/env python3
"""Check quotations in a draft against individual source files.

  python3 check_quotes.py context/message.md                # sources: inputs/ and other context Markdown files
  python3 check_quotes.py draft.md inputs/notes.md ...       # explicit sources

Reports source locations for verified quotes and lists skipped and unmatched
quotes separately. Exit 1 if any are unmatched. Copy the exact words from the
source or remove the quotation marks from your own wording.
"""
import re
import sys
from pathlib import Path

QUOTE = re.compile(r'"([^"\n]*)"|“([^”\n]*)”')
OMISSION = re.compile(r"\.{3}|…|\[[^\]]*\]")
PUNCTUATION = str.maketrans("’‘“”—–", "''\"\"--")


def normalize(text):
    return text.lower().translate(PUNCTUATION)


def quote_patterns(quote):
    patterns = []
    for part in OMISSION.split(normalize(quote)):
        part = part.strip(" \t.,;:!?-'\"")
        if not part:
            continue
        words = r"\s+".join(re.escape(word) for word in part.split())
        start = r"(?<!\w)" if re.match(r"\w", part[0]) else ""
        end = r"(?!\w)" if re.match(r"\w", part[-1]) else ""
        patterns.append(re.compile(start + words + end))
    return patterns


def find_match(patterns, source):
    """Return the first fragment's offset if all fragments appear in order."""
    offset = 0
    start = None
    for pattern in patterns:
        match = pattern.search(source, offset)
        if not match:
            return None
        if start is None:
            start = match.start()
        offset = match.end()
    return start


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    draft = Path(sys.argv[1])
    sources = [Path(p) for p in sys.argv[2:]]
    if not sources:
        sources = sorted(p for p in Path("inputs").rglob("*") if p.is_file())
        sources += sorted(Path("context").glob("*.md"))
    source_texts = [
        (path, normalize(path.read_text(encoding="utf-8", errors="replace")))
        for path in sources
        if path.resolve() != draft.resolve()
    ]
    draft_text = draft.read_text(encoding="utf-8")
    verified = unmatched = skipped = 0
    for match in QUOTE.finditer(draft_text):
        quote = match.group(1) if match.group(1) is not None else match.group(2)
        draft_line = draft_text.count("\n", 0, match.start()) + 1
        location = f"{draft}:{draft_line}"
        patterns = quote_patterns(quote)
        if not patterns:
            print(f'{location}: skipped quotation without literal text: "{quote}"')
            skipped += 1
            continue
        for path, source in source_texts:
            offset = find_match(patterns, source)
            if offset is not None:
                source_line = source.count("\n", 0, offset) + 1
                print(f'{location}: verified in {path}:{source_line}: "{quote}"')
                verified += 1
                break
        else:
            print(f'{location}: not in any source: "{quote}"')
            unmatched += 1
    print(f"{verified} verified, {unmatched} unmatched, {skipped} skipped quotation(s).")
    return 1 if unmatched else 0


if __name__ == "__main__":
    sys.exit(main())
