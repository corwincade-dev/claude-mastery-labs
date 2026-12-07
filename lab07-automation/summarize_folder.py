"""Lab 7 - Turn a folder of documents into one summary report.

What it does:
  1. Reads every .txt and .md file in a folder
  2. Asks Claude for a short structured summary of each one
  3. Writes everything into a single report file (report.md)

Run:
    pip install anthropic
    python summarize_folder.py sample_docs
"""
import sys
from datetime import date
from pathlib import Path

from anthropic import Anthropic

MODEL = "claude-sonnet-5-5"
PROMPT = """Summarize the document below for a busy manager.

Use exactly this format:
**One-line summary:** ...
**Key points:**
- ...
- ...
**Action items:** (write "None" if there are none)
- ...

<document name="{name}">
{text}
</document>"""


def summarize(client: Anthropic, name: str, text: str) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=600,
        messages=[
            {"role": "user", "content": PROMPT.format(name=name, text=text)}
        ],
    )
    return response.content[0].text.strip()


def main() -> None:
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "sample_docs")
    files = sorted(
        p for p in folder.iterdir() if p.suffix.lower() in {".txt", ".md"}
    )
    if not files:
        sys.exit(f"No .txt or .md files found in '{folder}'.")

    client = Anthropic()
    today = f"{date.today():%B %d, %Y}"
    sections = [
        "# Document Summary Report\n\n"
        f"_Generated {today} - {len(files)} documents_\n"
    ]

    for i, path in enumerate(files, start=1):
        print(f"[{i}/{len(files)}] Summarizing {path.name} ...")
        text = path.read_text(encoding="utf-8", errors="replace")
        text = text[:50_000]  # keep very long files manageable
        summary = summarize(client, path.name, text)
        sections.append(f"\n## {i}. {path.name}\n\n{summary}\n")

    out = Path("report.md")
    out.write_text("".join(sections), encoding="utf-8")
    print(f"\nDone! Open {out.resolve()}")


if __name__ == "__main__":
    main()
