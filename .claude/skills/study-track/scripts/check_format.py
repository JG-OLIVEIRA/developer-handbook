"""Checks every track against the format in CLAUDE.md, and the root index.

Usage: python check_format.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
UNNUMBERED = {"Ordem sugerida", "Projetos práticos", "Leitura geral"}


def anchor(heading):
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def check_track(text):
    problems = []
    if not re.match(r"# .+: trilha de estudos\n", text):
        problems.append("title is not '# <Assunto>: trilha de estudos'")
    headings = re.findall(r"^## (.+)$", text, re.M)
    sections = [h for h in headings if re.match(r"\d+\. ", h)]
    problems += [f"unexpected section: {h}" for h in headings if h not in sections and h not in UNNUMBERED]
    if [int(h.split(".")[0]) for h in sections] != list(range(1, len(sections) + 1)):
        problems.append("sections are not numbered in sequence")

    rows = re.findall(r"^\| (\d+) \| \[(.+?)\]\(#(.+?)\) \| (?:Fundamentos|Implementação) \|$", text, re.M)
    if [(f"{n}. {name}", link) for n, name, link in rows] != [(h, anchor(h)) for h in sections]:
        problems.append("'Ordem sugerida' table does not match the sections or their anchors")

    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        if line.startswith(("- 🎥", "- 📄")):
            if not re.fullmatch(r"- (🎥|📄) \[.+\]\(https?://\S+\)( `(PT|EN)`)?\\", line):
                problems.append(f"line {number}: entry out of format")
            elif number == len(lines) or not re.match(r"  \S", lines[number]):
                problems.append(f"line {number}: entry without a description")

    for name, used in re.findall(r"^\| `(.+?)` \| .+ \| ([\d ae,]+) \|$", text, re.M):
        if any(not 1 <= int(n) <= len(sections) for n in re.findall(r"\d+", used)):
            problems.append(f"project {name}: section that does not exist")
    return problems


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    tracks = sorted(ROOT.glob("[!.]*/README.md"))
    report = []
    for path in tracks:
        name = path.parent.name
        report += [f"{name}: {p}" for p in check_track(path.read_text(encoding="utf-8"))]
        if f"]({name}/README.md)" not in index:
            report.append(f"{name}: missing from the root README.md")
    for link in re.findall(r"\]\(([^)#:]+)\)", index):
        if not (ROOT / link).exists():
            report.append(f"root README.md: broken link {link}")
    print("\n".join(report) or f"{len(tracks)} tracks OK")
    sys.exit(bool(report))


if __name__ == "__main__":
    main()
