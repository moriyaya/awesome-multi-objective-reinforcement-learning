"""Render the GitHub index from the curated CSV. Python 3.9+, no dependencies."""
import argparse
import csv
import datetime
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
TRACKS = {
    "start": ("Surveys and foundations", "What should a learning algorithm return when preferences are unknown?"),
    "front": ("Pareto front discovery", "Compare populations, local search and policy sets under the same interaction budget."),
    "pref": ("Preferences and adaptation", "How does a policy respond to weights, desired returns or human feedback?"),
    "limits": ("Constraints and priorities", "Distinguish a feasibility budget, a strict priority order and a worst-objective criterion."),
    "offline": ("Offline learning", "What trade-offs can a fixed dataset support when preferences arrive later?"),
    "theory": ("Theory and risk", "Check which policy classes, feedback and utility functions each guarantee assumes."),
    "eval": ("Benchmarks and evaluation", "Which behaviors can a set-level metric hide?"),
    "apps": ("Control and multiple agents", "How do changing conditions and multiple agents affect deployment?"),
    "alignment": ("Multi-reward alignment", "Adjacent work on conflicting rewards in model training. These methods need not recover a Pareto front."),
}
LABELS = {"", "Code", "Library", "Repository", "Project", "Announced", "On request"}
STATES = {"Published": "", "Program": "program", "Poster": "poster", "Workshop": "workshop", "Accepted": "accepted", "Preprint": "preprint"}


def read_rows():
    with (ROOT / "papers.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    seen = {}
    for line, r in enumerate(rows, start=2):
        def require(ok, problem):
            if not ok:
                raise ValueError(f"papers.csv line {line} — {problem}")

        require(None not in r and None not in r.values(), "wrong column count")
        require(all(r[k].strip() for k in ("title", "focus", "venue")), "missing text")
        require(all(not re.search(r"[|<>\\\r\n]", v) and v == v.strip() for v in r.values()), "invalid Markdown or whitespace")
        require(r["track"] in TRACKS and r["status"] in STATES, "unknown track or publication status")
        require(re.fullmatch(r"\d{4}", r["year"]), "invalid year")
        require(r["resource"] in LABELS and bool(r["resource"]) == bool(r["resource_url"]), "check resource")
        for value in [r["url"]] + ([r["resource_url"]] if r["resource"] else []):
            require(urlsplit(value).scheme == "https" and urlsplit(value).hostname and not re.search(r"[()\s]", value), "invalid URL")
        ax = r["arxiv"]
        require(not ax or re.fullmatch(r"\d{4}\.\d{4,5}", ax), "use a version-free arXiv ID")
        if r["status"] == "Preprint" and r["venue"] == "arXiv":
            require(ax and r["url"] == "https://arxiv.org/abs/" + ax, "check arXiv link")
        for key in (re.sub(r"[\W_]+", "", r["title"].casefold()), r["url"].lower().rstrip("/"), ax):
            if key:
                require(key not in seen, f"duplicate of line {seen.get(key)}")
                seen[key] = line
    return rows


def table(rows):
    output = []
    for key, (heading, blurb) in TRACKS.items():
        group = [r for r in rows if r["track"] == key]
        output.extend([f'<a name="{key}"></a>', "", f"### {heading}", "", blurb, "",
                       "| Year | Paper and reading cue | Resources |", "|:---:|:---|:---|"])
        for r in sorted(group, key=lambda r: (-int(r["year"]), r["status"] == "Preprint", r["venue"])):
            status = STATES[r["status"]]
            venue = "**" + r["venue"] + "**" + (f" ({status})" if status else "")
            links = []
            if r["arxiv"] and r["url"] != "https://arxiv.org/abs/" + r["arxiv"]:
                links.append(f"[arXiv](https://arxiv.org/abs/{r['arxiv']})")
            if r["resource"]:
                links.append(f"[{r['resource']}]({r['resource_url']})")
            else:
                links.append("—")
            title = r["title"].replace("[", r"\[").replace("]", r"\]")
            output.append(f"| {r['year']} | [{title}]({r['url']})<br>{venue} · {r['focus']} | {'<br>'.join(links)} |")
        output.extend(["", "[↑ Index](#index)", ""])
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--date", type=datetime.date.fromisoformat)
    args = parser.parse_args()
    rows = read_rows()
    raw = README.read_text(encoding="utf-8")
    year = max(r["year"] for r in rows)
    ncode = sum(r["resource"] == "Code" for r in rows)
    recent = sum(r["year"] == year for r in rows)
    counts = f"{len(rows)} papers · {recent} from {year} · {ncode} with author code"
    def badge(label, n, anchor):
        return f"[![{label}](https://img.shields.io/badge/{label}-{n}-18796F?style=flat-square&labelColor=183047)](#{anchor})"
    blocks = {
        "stats": " ".join([badge("Papers", len(rows), "papers"), badge(year, recent, "papers"), badge("Code", ncode, "resources")]),
        "catalog": table(rows).strip(),
    }
    if args.date:
        blocks["date"] = f"Last update · **{args.date.isoformat()}** &ensp; [What changed](CHANGELOG.md)"
    output = raw
    for tag, content in blocks.items():
        start, end = f"<!-- {tag} -->", f"<!-- /{tag} -->"
        if output.count(start) != 1 or output.count(end) != 1:
            sys.exit(f"Missing or repeated marker {tag}")
        output = output.split(start)[0] + start + "\n\n" + content + "\n\n" + end + output.split(end)[1]
    if args.check and output != raw:
        sys.exit("README differs from papers.csv. Run python3 scripts/catalog.py")
    if output != raw:
        README.write_text(output, encoding="utf-8")
    print(counts)


if __name__ == "__main__":
    main()
