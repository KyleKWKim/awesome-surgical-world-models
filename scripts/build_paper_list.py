#!/usr/bin/env python3
"""Build the paper lists of README.md from the LaTeX tables and references/references.bib.

    python3 scripts/build_paper_list.py            # rewrite the lists in README.md
    python3 scripts/build_paper_list.py --check    # exit 1 if README.md is out of date

The lists are written between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->
of README.md. Edit the tables and the bibliography, never the generated lists.
Every row comes from a table of the article; nothing is added here.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BIB = ROOT / "references" / "references.bib"
README = ROOT / "README.md"


# ---------------------------------------------------------------- bibliography
def read_bib(path):
    text = path.read_text(encoding="utf-8")
    entries = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),", text):
        start, depth, i = m.end(), 1, m.end()
        while depth and i < len(text):
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        body = text[start:i - 1]
        fields = {}
        for f in re.finditer(r"(\w+)\s*=\s*\{", body):
            j, d = f.end(), 1
            while d and j < len(body):
                d += {"{": 1, "}": -1}.get(body[j], 0)
                j += 1
            fields[f.group(1).lower()] = body[f.end():j - 1]
        fields["type"] = m.group(1).lower()
        entries[m.group(2).strip()] = fields
    return entries


def link(e):
    if e.get("doi"):
        return "https://doi.org/" + e["doi"]
    for key in ("howpublished", "url", "note"):
        u = re.search(r"\\url\{([^}]+)\}", e.get(key, "")) or (
            re.match(r"https?://\S+$", e.get(key, "").strip()) and re.match(r"(.*)", e[key].strip()))
        if u:
            return u.group(1)
    if e.get("eprint"):
        return "https://arxiv.org/abs/" + e["eprint"]
    return ""


def venue(e):
    v = e.get("journal") or e.get("booktitle") or ""
    if not v:
        hp = e.get("howpublished", "") + " " + e.get("note", "")
        if "arxiv" in hp.lower():
            v = "arXiv preprint"
        elif "medrxiv" in hp.lower():
            v = "medRxiv preprint"
        elif "preprint" in hp.lower():
            v = "Preprint"
        elif e.get("publisher") or e.get("institution"):
            v = e.get("publisher") or e.get("institution")
        else:
            v = "Technical report or web page"
    return clean(v)


# ---------------------------------------------------------------- LaTeX to text
ACCENTS = {"'": "\u0301", "`": "\u0300", '"': "\u0308", "^": "\u0302", "~": "\u0303", "c": "\u0327", "v": "\u030c"}


def clean(s):
    s = re.sub(r"\\(?:citep|citealp|citet|cite)\{[^}]*\}", "", s)
    s = re.sub(r"\\gapclaim\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\(?:emph|textit|textbf|mathrm|text|mbox)\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\url\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\([`'\"^~])\{?([A-Za-z])\}?", lambda m: m.group(2) + ACCENTS[m.group(1)], s)
    s = re.sub(r"\\([cv])\{([A-Za-z])\}", lambda m: m.group(2) + ACCENTS[m.group(1)], s)
    rep = [(r"\yes", "yes"), (r"\no", "no"), (r"\half", "partial"), (r"\unk", "unknown"),
           (r"$\sim$", "∼"), (r"\sim", "∼"), (r"$\to$", "→"), (r"\to", "→"), (r"$\times$", "×"), (r"\times", "×"),
           (r"$\le$", "≤"), (r"$\ge$", "≥"), (r"$>$", ">"), (r"$<$", "<"), (r"\pm", "±"), (r"\%", "%"), (r"\&", "&"),
           (r"\_", "_"), (r"\,", " "), ("\\ ", " "), ("~", " "), ("---", "—"), ("--", "–"), (r"\dagger", "†"),
           (r"\ddagger", "‡"), (r"\S", "§"), (r"\P", "¶"), (r"\|", "‖"), (r"\pi", "π"), (r"\approx", "≈")]
    for a, b in rep:
        s = s.replace(a, b)
    s = re.sub(r"\^\{?([^{}\s$]+)\}?", lambda m: m.group(1) if m.group(1)[0] in "†‡§¶‖" else "^" + m.group(1), s)
    s = s.replace("``", "\u201c").replace("''", "\u201d")
    s = s.replace("$", "").replace("{", "").replace("}", "")
    s = s.replace("|", "\\|")
    return re.sub(r"\s+", " ", s).strip().rstrip(";").strip()


def system(cell):
    """First cell of a row without the citation commands and the status letters (J, P, M) of the table."""
    s = clean(cell)
    s = re.sub(r"\((\d{4}(?:[–/]\d{2,4})?); [JPM]\)", r"(\1)", s)
    s = re.sub(r"\s*\([JPM]\)", "", s)
    s = re.sub(r"\s+;", ";", s)
    return s


def split_cells(line):
    cells, depth, cur, i = [], 0, "", 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            cur += line[i:i + 2]
            i += 2
            continue
        depth += {"{": 1, "}": -1}.get(c, 0)
        if c == "&" and depth == 0:
            cells.append(cur)
            cur = ""
        else:
            cur += c
        i += 1
    cells.append(cur)
    return [c.strip() for c in cells]


def rows(tex_path):
    """Yield ('group', name) and ('row', cells, keys) in table order."""
    body = tex_path.read_text(encoding="utf-8")
    body = body.split("\\endlastfoot", 1)[-1] if "\\endlastfoot" in body else body.split("\\midrule", 1)[-1]
    for raw in body.split("\\\\"):
        line = "\n".join(l for l in raw.splitlines() if not l.lstrip().startswith("%")).strip()
        line = re.sub(r"^\\(?:midrule|toprule|bottomrule)\s*", "", line).strip()
        if not line or line.startswith("\\end") or line.startswith("\\insert"):
            continue
        g = re.match(r"\\multicolumn\{\d+\}\{[^}]*\}\{\s*\\emph\{(.*)\}\s*\}\s*$", line, re.S)
        if g:
            yield ("group", clean(g.group(1)))
            continue
        if "&" not in line:
            continue
        cells = split_cells(line)
        keys = [k.strip() for grp in re.findall(r"\\cite[pt]?\{([^}]*)\}", cells[0]) for k in grp.split(",")]
        yield ("row", cells, keys)


def paper_links(keys, bib):
    out = []
    for k in keys:
        e = bib.get(k)
        if not e:
            sys.exit(f"{k}: not in {BIB.relative_to(ROOT)}")
        title = clean(e.get("title", k)).rstrip(".")
        url = link(e)
        out.append((f"[{title}]({url})" if url else title) + f", *{venue(e)}*")
    return "<br>".join(out)


# ---------------------------------------------------------------- the lists
def table(header, body):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(r) + " |" for r in body]
    return "\n".join(lines)


def world_models(bib):
    out, body = [], []
    for item in rows(ROOT / "tables" / "table2_surgical_world_models.tex"):
        if item[0] == "group":
            if body:
                out.append(table(["System", "Paper", "Conditioning", "Role"], body))
                body = []
            out.append(f"\n#### {item[1]}\n")
            continue
        _, cells, keys = item
        papers = paper_links(keys, bib)
        role = clean(cells[4]) if len(cells) > 4 else ""
        body.append([system(cells[0]), papers, clean(cells[2]), role])
    if body:
        out.append(table(["System", "Paper", "Conditioning", "Role"], body))
    return "\n".join(out).strip()


def simulators(bib):
    body = []
    for item in rows(ROOT / "tables" / "table1_physics_simulators.tex"):
        if item[0] != "row":
            continue
        _, cells, keys = item
        papers = paper_links(keys, bib)
        body.append([system(cells[0]), papers, clean(cells[1]), clean(cells[2])])
    return table(["Simulator", "Paper", "Engine", "Tissue model"], body)


def datasets(bib):
    out, body = [], []
    for item in rows(ROOT / "tables" / "table3_datasets.tex"):
        if item[0] == "group":
            if body:
                out.append(table(["Dataset", "Paper", "Setting", "Scale", "Licence"], body))
                body = []
            out.append(f"\n#### {item[1]}\n")
            continue
        _, cells, keys = item
        papers = paper_links(keys, bib)
        body.append([system(cells[0]), papers, clean(cells[1]), clean(cells[2]), clean(cells[-1])])
    if body:
        out.append(table(["Dataset", "Paper", "Setting", "Scale", "Licence"], body))
    return "\n".join(out).strip()


def reviews(bib):
    body = []
    for item in rows(ROOT / "tables" / "related_reviews.tex"):
        if item[0] != "row":
            continue
        _, cells, keys = item
        papers = paper_links(keys, bib)
        body.append([system(cells[0]), papers, clean(cells[1])])
    return table(["Review", "Paper", "Scope"], body)


SECTIONS = {"world-models": world_models, "simulators": simulators, "datasets": datasets, "reviews": reviews}


def main():
    bib = read_bib(BIB)
    text = README.read_text(encoding="utf-8")
    new = text
    for name, fn in SECTIONS.items():
        pat = re.compile(rf"(<!-- BEGIN:{name} -->\n).*?(\n<!-- END:{name} -->)", re.S)
        if not pat.search(new):
            sys.exit(f"README.md: markers for {name} not found")
        new = pat.sub(lambda m: m.group(1) + fn(bib) + m.group(2), new)
    if "--check" in sys.argv:
        sys.exit(0 if new == text else "README.md is out of date: run scripts/build_paper_list.py")
    README.write_text(new, encoding="utf-8")
    print("README.md lists rebuilt")


if __name__ == "__main__":
    main()
