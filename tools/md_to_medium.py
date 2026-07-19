"""
Preprocess a Harness Engineering article for Medium import.

- Strips the top "Diagram Note" callout block.
- Strips every "**Design Brief**" block that precedes a Mermaid diagram.
- Replaces each ```mermaid ... ``` block with a Markdown image reference
  pointing to the pre-rendered PNG at its GitHub raw URL.
- Uses the article's own '### Figure NN --' heading (the most recent one before
  each Mermaid block) so figure numbering stays consistent with prose even when
  numbered figures are table-only (no Mermaid).

Output: <input>_medium.md ready to paste into medium.com/p/import.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# --- Configure these to match the target repo/branch/folder ------------------
GITHUB_USER = "KarthikeyanDhanakotti"
REPO = "The-Harness-Engineering"
BRANCH = "main"
DIAGRAMS_PATH = "articles/part-1-harness-engineering-101/diagrams"

FIGURE_HEADING_RE = re.compile(r"^\s*###\s+Figure\s+(\d+)\s*[\u2014-]", re.IGNORECASE)


def raw_url(figure_num: int) -> str:
    return (
        f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO}/{BRANCH}/"
        f"{DIAGRAMS_PATH}/Figure_{figure_num:02d}.png"
    )


def strip_diagram_note(text: str) -> str:
    """Remove the top-of-article '> **Diagram Note...**' blockquote and the
    trailing '---' separator immediately after it."""
    pattern = re.compile(
        r"^>\s*\*\*Diagram Note.*?\*\*\s*\n"      # header line
        r"(?:>.*\n)*"                             # subsequent quoted lines
        r"(?:\s*\n)*"                             # blank lines
        r"(?:---\s*\n)?"                          # optional separator
        r"(?:\s*\n)*",                            # trailing blank lines
        flags=re.MULTILINE,
    )
    return pattern.sub("", text, count=1)


def transform(text: str) -> tuple[str, int, int]:
    """Return (transformed_text, briefs_removed, mermaid_replaced)."""
    text = strip_diagram_note(text)

    lines = text.splitlines()
    out: list[str] = []
    i = 0
    briefs_removed = 0
    mermaid_replaced = 0
    current_figure = 0        # Most recently seen "### Figure NN --" heading

    while i < len(lines):
        line = lines[i]

        # Track the current figure number from the '### Figure NN --' heading
        m = FIGURE_HEADING_RE.match(line)
        if m:
            current_figure = int(m.group(1))

        # 1. Design Brief block - delete from '**Design Brief**' and skip only
        #    subsequent bullet / blank lines. Stops at any non-bullet content
        #    (mermaid block, table, heading), so we don't accidentally swallow
        #    the next figure's heading when a figure has no Mermaid diagram.
        if line.strip() == "**Design Brief**":
            briefs_removed += 1
            i += 1
            while i < len(lines):
                s = lines[i].lstrip()
                if s.startswith("- ") or s == "":
                    i += 1
                else:
                    break
            while out and out[-1].strip() == "":
                out.pop()
            out.append("")  # single blank line before whatever comes next
            continue

        # 2. Mermaid block - replace with image link using the current figure #
        if line.lstrip().startswith("```mermaid"):
            mermaid_replaced += 1
            fig_num = current_figure if current_figure else mermaid_replaced
            out.append(f"![Figure {fig_num}]({raw_url(fig_num)})")
            i += 1
            while i < len(lines) and not lines[i].lstrip().startswith("```"):
                i += 1
            i += 1  # consume the closing ```
            continue

        out.append(line)
        i += 1

    return "\n".join(out), briefs_removed, mermaid_replaced


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python md_to_medium.py <input.md> [output.md]", file=sys.stderr)
        sys.exit(1)

    src = Path(sys.argv[1])
    if len(sys.argv) >= 3:
        dst = Path(sys.argv[2])
    else:
        dst = src.with_name(src.stem + "_medium.md")

    text = src.read_text(encoding="utf-8")
    transformed, briefs, figs = transform(text)
    dst.write_text(transformed, encoding="utf-8")

    print(f"OK  Wrote {dst}")
    print(f"    {figs} Mermaid blocks -> image references (numbered from article headings)")
    print(f"    {briefs} Design Brief blocks removed")
    print(f"    Length: {len(text):,} chars -> {len(transformed):,} chars")


if __name__ == "__main__":
    main()
