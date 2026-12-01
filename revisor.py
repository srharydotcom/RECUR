"""Browse the course indexes or generate a guide with local PDF links."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def source(label, relative, folder):
    if folder is None:
        return label
    filename, _, page = relative.partition("#")
    path = folder / unquote(filename)
    if path.is_file():
        return f"[{label}]({path.resolve().as_uri()}{'#' + page if page else ''})"
    return f"{label} (file unavailable)"


def guide(course, library=None, query=""):
    index = json.loads((DATA / f"{course}.json").read_text(encoding="utf-8-sig"))
    rows = index["questions"] if isinstance(index, dict) else index
    slides = json.loads((DATA / "lecture-map.json").read_text(encoding="utf-8-sig"))
    folder = library / course if library else None
    groups = defaultdict(list)
    for row in rows:
        topic = row.get("method") or row["workflow"]
        if query.casefold() in topic.casefold():
            groups[topic].append(row)
    def paper_count(topic):
        return len({r["file"] for r in groups[topic]})
    lines = [f"# {course} revision guide", "", "Topics ranked by distinct exam papers.", ""]
    if not groups:
        lines.append("No matching topics.")
    for topic in sorted(groups, key=lambda t: (-paper_count(t), t)):
        items = sorted(groups[topic], key=lambda r: (bool(r.get("priority")), r["date"]), reverse=True)
        lines.extend([f"## {topic}", "", f"{paper_count(topic)} distinct papers · {len(items)} practice entries", ""])
        for row in items:
            file = row["file"].removeprefix("past-papers/")
            page = row.get("page") or row["pdf_page"]
            label = f"{row['date']} · {row['question']} · p. {page}"
            ref = source(label, f"past-papers/{file}#page={page}", folder)
            lines.append(f"- **{ref}** — {row.get('task') or row['description']}")
            if row.get("priority_reason"):
                lines.append(f"  - Practice first. {row['priority_reason']} Related entries: {row['repeats_ids']}.")
            refs = row.get("lecture_references")
            if not isinstance(refs, list):
                refs = slides.get(topic, [])
            for slide in refs:
                if isinstance(slide, dict):
                    slide = f"{slide['file']}#page={slide['pdf_page']}"
                lines.append("  - " + source(Path(slide).name, slide, folder))
            if row.get("coverage"):
                lines.append("  - Slide coverage: " + row["coverage"])
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course", choices=["COMP2119", "ELEC2346", "ELEC2441"])
    parser.add_argument("--topic", default="", help="Match part of a topic name")
    parser.add_argument("--library", type=Path, help="Folder containing course directories and PDFs")
    parser.add_argument("--output", type=Path, help="Save a UTF-8 Markdown guide")
    args = parser.parse_args()
    report = guide(args.course, args.library, args.topic)
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        import sys
        sys.stdout.reconfigure(encoding="utf-8")
        print(report)

