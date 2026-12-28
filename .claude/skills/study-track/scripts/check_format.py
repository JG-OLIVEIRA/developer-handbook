"""Checks the tracks in README.md against the format in CLAUDE.md, and its relative links.

Usage: python check_format.py
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TRACKS_HEADING = "# Trilhas de estudo\n"
UNNUMBERED = {"Ordem sugerida", "Projetos práticos", "Leitura geral"}


def anchor(heading):
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def split_tracks(text):
    """Returns the text before the first track and a (name, body) pair for each track."""
    head, *parts = re.split(r"^## (.+)\n", text, flags=re.M)
    return head, list(zip(parts[::2], parts[1::2]))


def check_track(text):
    problems = []
    headings = re.findall(r"^### (.+)$", text, re.M)
    sections = [h for h in headings if re.match(r"\d+\. ", h)]
    problems += [f"unexpected section: {h}" for h in headings if h not in sections and h not in UNNUMBERED]
    if not sections or [int(h.split(".")[0]) for h in sections] != list(range(1, len(sections) + 1)):
        problems.append("sections are missing or not numbered in sequence")

    rows = re.findall(r"^\| (\d+) \| \[(.+?)\]\(#(.+?)\) \| (?:Fundamentos|Implementação) \|$", text, re.M)
    if [(f"{n}. {name}", link) for n, name, link in rows] != [(h, anchor(h)) for h in sections]:
        problems.append("'Ordem sugerida' table does not match the sections or their anchors")

    lines = text.splitlines()
    for number, line in enumerate(lines):
        if line.startswith(("- 🎥", "- 📄")):
            if not re.fullmatch(r"- (🎥|📄) \[.+\]\(https?://\S+\)( `(PT|EN)`)?\\", line):
                problems.append(f"entry out of format: {line[:80]}")
            elif number + 1 == len(lines) or not re.match(r"  \S", lines[number + 1]):
                problems.append(f"entry without a description: {line[:80]}")

    for name, used in re.findall(r"^\| `(.+?)` \| .+ \| ([\d ae,]+) \|$", text, re.M):
        if any(not 1 <= int(n) <= len(sections) for n in re.findall(r"\d+", used)):
            problems.append(f"project {name}: section that does not exist")
    return problems


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    content = (ROOT / "README.md").read_text(encoding="utf-8")
    intro, found, tracks_text = content.partition("\n" + TRACKS_HEADING)
    if not found:
        sys.exit(f"README.md: heading not found: {TRACKS_HEADING.strip()}")
    _, tracks = split_tracks(tracks_text)
    report = [f"{name}: {p}" for name, body in tracks for p in check_track(body)]

    index = re.findall(r"^- \[(.+?)\]\(#(.+?)\): \S", intro, re.M)
    if index != [(name, anchor(name)) for name, _ in tracks]:
        report.append("the track index does not match the tracks, their order or their anchors")

    # GitHub adds a suffix to the anchor of a repeated heading, which would break the links to it.
    anchors = Counter(anchor(h) for h in re.findall(r"^#+ (.+)$", content, re.M))
    linked = set(re.findall(r"\]\(#(.+?)\)", content))
    report += [f"broken anchor: #{a}" for a in sorted(linked - set(anchors))]
    report += [f"heading linked but repeated: #{a}" for a in sorted(linked) if anchors[a] > 1]

    for link in re.findall(r"\]\(([^)#:]+)\)", content):
        if not (ROOT / link).exists():
            report.append(f"README.md: broken link {link}")
    print("\n".join(report) or f"{len(tracks)} tracks OK")
    sys.exit(bool(report))


if __name__ == "__main__":
    main()
