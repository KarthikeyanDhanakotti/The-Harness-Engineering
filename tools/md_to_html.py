"""Convert Harness_Engineering_101.md to a self-contained HTML with embedded PNG diagrams."""
import re
import sys
import pathlib
import markdown


def main():
    md_path = pathlib.Path(sys.argv[1])
    html_path = pathlib.Path(sys.argv[2])
    img_dir = "Harness_Engineering_101_diagrams"

    text = md_path.read_text(encoding="utf-8")

    # Replace each ```mermaid``` code block with an <img> referencing the pre-rendered PNG
    counter = [0]

    def repl(_match):
        counter[0] += 1
        return (
            f'<div class="figure">'
            f'<img src="{img_dir}/Figure_{counter[0]:02d}.png" '
            f'alt="Figure {counter[0]}" />'
            f'</div>'
        )

    text = re.sub(r"```mermaid\r?\n.*?```", repl, text, flags=re.DOTALL)

    # Convert Markdown → HTML
    html_body = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "sane_lists", "attr_list", "nl2br"],
    )

    css = """
    body {
      font-family: -apple-system, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
      max-width: 900px; margin: 40px auto; padding: 20px;
      line-height: 1.65; color: #24292f;
    }
    h1 { font-size: 2.2em; border-bottom: 2px solid #d0d7de; padding-bottom: 8px; }
    h2 { font-size: 1.6em; border-bottom: 1px solid #d0d7de; padding-bottom: 6px; margin-top: 40px; }
    h3 { font-size: 1.25em; margin-top: 28px; color: #0969da; }
    h4 { font-size: 1.05em; margin-top: 20px; }
    p { margin: 10px 0; }
    code {
      background: #f6f8fa; padding: 2px 6px; border-radius: 4px;
      font-family: "Cascadia Code", Consolas, "Courier New", monospace; font-size: 90%;
    }
    pre {
      background: #f6f8fa; padding: 14px; border-radius: 6px;
      overflow-x: auto; font-size: 88%; page-break-inside: avoid;
    }
    pre code { padding: 0; background: none; }
    blockquote {
      border-left: 4px solid #0969da; padding: 10px 16px;
      background: #f6f8fa; margin: 16px 0; color: #24292f;
      page-break-inside: avoid;
    }
    blockquote p { margin: 4px 0; }
    table {
      border-collapse: collapse; margin: 16px 0; width: 100%;
      page-break-inside: avoid; font-size: 92%;
    }
    th, td { border: 1px solid #d0d7de; padding: 8px 12px; text-align: left; vertical-align: top; }
    th { background: #f6f8fa; font-weight: 600; }
    tr:nth-child(even) { background: #fafbfc; }
    img { max-width: 100%; height: auto; display: block; margin: 12px auto; }
    .figure { text-align: center; page-break-inside: avoid; margin: 24px 0; }
    hr { border: none; border-top: 2px solid #d0d7de; margin: 32px 0; }
    ul, ol { margin: 10px 0; padding-left: 28px; }
    li { margin: 4px 0; }
    a { color: #0969da; text-decoration: none; }
    a:hover { text-decoration: underline; }
    @page { size: A4; margin: 18mm 15mm; }
    @media print {
      body { max-width: 100%; margin: 0; padding: 0; }
      h1, h2, h3 { page-break-after: avoid; }
      .figure, pre, blockquote, table { page-break-inside: avoid; }
    }
    """

    full_html = (
        f'<!DOCTYPE html>\n<html><head><meta charset="utf-8">'
        f'<title>Harness Engineering 101</title>'
        f'<style>{css}</style></head>\n<body>\n{html_body}\n</body></html>'
    )

    html_path.write_text(full_html, encoding="utf-8")
    print(f"Wrote {html_path} ({len(full_html):,} bytes, {counter[0]} figures embedded)")


if __name__ == "__main__":
    main()
