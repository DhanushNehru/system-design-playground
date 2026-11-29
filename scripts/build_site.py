"""Generate the website sources (site_docs/) from the repo's markdown, then run mkdocs build.

The concept READMEs stay the single source of truth. This script copies them into a
staging tree, rewrites repo-relative links to site links, turns the interview
questions into tap-to-reveal blocks, embeds the demo sources, and generates the
home page, contribute page and nav. Output goes to public/ via `mkdocs build`.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "site_docs"
BASE_CONFIG = ROOT / "site" / "mkdocs.base.yml"
CONFIG = ROOT / "mkdocs.yml"
ASSETS = ROOT / "site" / "assets"
REPO = "https://github.com/DhanushNehru/system-design-playground"
LEVELS = ["easy", "medium", "hard"]

LINK_CONCEPT = re.compile(r"\]\((?:\.\./)*(?:easy|medium|hard)/(\d{2}-[a-z0-9-]+)/README\.md(#[^)]+)?\)")
LINK_INDEX = re.compile(r"\]\((?:\.\./)+README\.md(#[^)]+)?\)")
LINK_CAPSTONE = re.compile(r"\]\((?:\.\./)*capstone/ai-chat-app/README\.md(#[^)]+)?\)")
LINK_CONTRIB = re.compile(r"\]\((?:\.\./)*CONTRIBUTING\.md(#[^)]+)?\)")
LINK_LICENSE = re.compile(r"\]\((?:\.\./)*LICENSE\)")
LINK_ISSUES = re.compile(r"\]\((?:\.\./)+issues([^)]*)\)")


def collect_concepts():
    out = []
    for level in LEVELS:
        for folder in sorted((ROOT / level).iterdir()):
            if not folder.is_dir():
                continue
            readme = folder / "README.md"
            text = readme.read_text(encoding="utf-8")
            title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
            out.append({
                "level": level,
                "slug": folder.name,
                "folder": folder,
                "title": title,
                "text": text,
                "demo": (folder / "demo.py").exists(),
                "num": int(folder.name[:2]),
            })
    return out


def rewrite_links(text, page):
    """page is 'concept' (pages live in concepts/) or 'capstone' (lives at docs root)."""
    prefix = "" if page == "concept" else "concepts/"
    up = "../" if page == "concept" else ""

    def concept_sub(m):
        return "](" + prefix + m.group(1) + ".md" + (m.group(2) or "") + ")"

    text = LINK_CONCEPT.sub(concept_sub, text)
    text = LINK_INDEX.sub(lambda m: "](" + up + "index.md#concepts)", text)
    text = LINK_CAPSTONE.sub(lambda m: "](" + up + "capstone.md)", text)
    text = LINK_CONTRIB.sub("](" + REPO + "/blob/main/CONTRIBUTING.md)", text)
    text = LINK_LICENSE.sub("](" + REPO + "/blob/main/LICENSE)", text)
    text = LINK_ISSUES.sub(lambda m: "](" + REPO + "/issues" + m.group(1) + ")", text)
    return text


def quizify(text):
    """Turn **Q: ...** / A: ... pairs in the interview section into collapsible blocks."""
    m = re.search(r"^## (\d+)\. Common interview questions\n(.*?)(?=^## )", text, re.S | re.M)
    if not m:
        return text
    body = m.group(2)
    chunks = re.split(r"\n?\*\*Q: ", body)
    out = ["## " + m.group(1) + ". Common interview questions\n\n*Tap a question to reveal the answer.*\n"]
    for chunk in chunks[1:]:
        question, sep, rest = chunk.partition("**")
        if not sep:
            continue
        answer = rest.strip()
        if answer.startswith("A:"):
            answer = answer[2:].strip()
        question = question.strip().replace('"', "'")
        indented = "\n".join(("    " + line) if line.strip() else "" for line in answer.splitlines())
        out.append('??? question "' + question + '"\n\n' + indented + "\n")
    return text[: m.start()] + "\n".join(out) + "\n" + text[m.end():]


def meta_block(c):
    lines = [
        "",
        '<div class="sdp-meta">',
        '<span class="sdp-badge sdp-' + c["level"] + '">' + c["level"].title() + "</span>",
    ]
    if c["demo"]:
        lines.append('<span class="sdp-badge sdp-demo">Demo included</span>')
    lines.append(
        '<label class="sdp-progress"><input type="checkbox" id="sdp-done" data-concept="'
        + c["slug"] + '"> Mark as done</label>'
    )
    lines.append(
        '<a class="sdp-edit" href="' + REPO + "/edit/main/" + c["level"] + "/" + c["slug"]
        + '/README.md">Edit this page on GitHub</a>'
    )
    lines.append("</div>")
    lines.append("")
    return "\n".join(lines)


def demo_section(c):
    code = (c["folder"] / "demo.py").read_text(encoding="utf-8").rstrip()
    fence = "```"
    parts = [
        "## Demo source",
        "",
        "This concept has a small runnable demo. It is plain Python (standard library only) and prints a before/after comparison. Press the button under the code to run it here.",
        "",
        fence + "python",
        code,
        fence,
        "",
        '<div class="sdp-run">',
        '<button type="button" class="sdp-run-btn">&#9654; Run demo in your browser</button>',
        '<span class="sdp-run-note">Runs Python in your browser with Pyodide. The first run downloads about 10 MB.</span>',
        '<pre class="sdp-run-out" hidden></pre>',
        "</div>",
        "",
        "Run it locally:",
        "",
        fence + "bash",
        "cd " + c["level"] + "/" + c["slug"],
        "python demo.py                  # prints the before/after",
        "python -m unittest test_demo    # runs the tests",
        fence,
        "",
        "[View demo.py on GitHub](" + REPO + "/blob/main/" + c["level"] + "/" + c["slug"] + "/demo.py) · "
        "[View the tests](" + REPO + "/blob/main/" + c["level"] + "/" + c["slug"] + "/test_demo.py)",
        "",
    ]
    return "\n".join(parts)


def build_concept_page(c):
    text = c["text"]
    text = rewrite_links(text, "concept")
    text = quizify(text)
    m = re.search(r"^\*Level: .+\*$", text, re.M)
    insert_at = m.end() if m else re.search(r"^# .+$", text, re.M).end()
    text = text[:insert_at] + meta_block(c) + text[insert_at:]
    if c["demo"]:
        lm = re.search(r"^## \d+\. Links", text, re.M)
        text = text[: lm.start()] + demo_section(c) + "\n" + text[lm.start():]
    return text


def build_capstone_page():
    src = (ROOT / "capstone" / "ai-chat-app" / "README.md").read_text(encoding="utf-8")
    text = rewrite_links(src, "capstone")
    text = text.replace("#the-50-concepts", "#concepts")
    block = "\n".join([
        "",
        '<div class="sdp-meta">',
        '<span class="sdp-badge sdp-capstone">Capstone</span>',
        '<a class="sdp-edit" href="' + REPO + '/edit/main/capstone/ai-chat-app/README.md">Edit this page on GitHub</a>',
        "</div>",
        "",
    ])
    m = re.search(r"^# .+$", text, re.M)
    return text[: m.end()] + block + text[m.end():]


def home_page(concepts):
    rows = []
    for c in concepts:
        demo = "yes" if c["demo"] else "no"
        rows.append(
            '<tr data-level="' + c["level"] + '" data-demo="' + demo + '" data-concept="' + c["slug"] + '">'
            '<td class="sdp-done-cell"></td>'
            "<td>" + str(c["num"]) + "</td>"
            '<td><a href="concepts/' + c["slug"] + '/">' + c["title"] + "</a></td>"
            '<td><span class="sdp-badge sdp-' + c["level"] + '">' + c["level"].title() + "</span></td>"
            "<td>" + ("Yes" if c["demo"] else "–") + "</td></tr>"
        )
    table = "\n".join(rows)
    return """---
hide:
  - toc
---

# System Design Playground

Learn system design the easy way: 50 concepts explained in plain English, with diagrams, interview questions and small runnable demos. Free and open source.

[Start with concept 1](concepts/01-client-server.md){ .md-button .md-button--primary }
[Try the capstone](capstone.md){ .md-button }
[Contribute](contribute.md){ .md-button }
[Star on GitHub](https://github.com/DhanushNehru/system-design-playground){ .md-button }
[Follow on X](https://x.com/intent/follow?screen_name=Dhanush_Nehru){ .md-button }

New here? Start with [Client and server](concepts/01-client-server.md) and follow the **Next** link at the bottom of each page. Done Easy and Medium? Combine 17 concepts in the [AI chat app capstone](capstone.md).

<p id="sdp-progress-summary" class="sdp-summary"></p>

## The 50 concepts { #concepts }

<div class="sdp-filters">
<button data-filter="all" class="active">All</button>
<button data-filter="easy">Easy</button>
<button data-filter="medium">Medium</button>
<button data-filter="hard">Hard</button>
<button data-filter="demo">With demos</button>
</div>

<table id="sdp-table">
<thead><tr><th></th><th>#</th><th>Concept</th><th>Level</th><th>Demo</th></tr></thead>
<tbody>
""" + table + """
</tbody>
</table>
"""


def contribute_page():
    return """# Contribute

Fixes and new ideas are welcome. This site is generated from the markdown in the
[GitHub repo](https://github.com/DhanushNehru/system-design-playground), so every
contribution is a normal pull request against the same files you are reading.

## Ways to help

- **Fix a concept** - spotted something wrong or unclear? [Open a fix request](https://github.com/DhanushNehru/system-design-playground/issues/new?template=fix-concept.yml), or edit the page directly with the "Edit this page on GitHub" link on any concept.
- **Suggest a demo** - have an idea for a small runnable demo? [Open a demo idea](https://github.com/DhanushNehru/system-design-playground/issues/new?template=demo-request.yml).
- **Pick up an issue** - the [open issues](https://github.com/DhanushNehru/system-design-playground/issues) include [good first issues](https://github.com/DhanushNehru/system-design-playground/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) if you are new to the project.
- **Translate or improve diagrams** - translations and clearer diagrams are welcome too; check the issue labels.

## Ground rules

- Read [CONTRIBUTING.md](https://github.com/DhanushNehru/system-design-playground/blob/main/CONTRIBUTING.md) before opening a pull request. Demos stay small, offline and standard-library only.
- Be kind: the [code of conduct](https://github.com/DhanushNehru/system-design-playground/blob/main/CODE_OF_CONDUCT.md) applies.
- Every push runs the repo's checks and demo tests through GitHub Actions, and the site rebuilds itself when a change lands on main.
"""


def write_nav(concepts):
    lines = ["nav:", "  - Home: index.md"]
    for level in LEVELS:
        first = next(c for c in concepts if c["level"] == level)
        last = [c for c in concepts if c["level"] == level][-1]
        lines.append("  - " + level.title() + " (" + str(first["num"]) + "-" + str(last["num"]) + "):")
        for c in concepts:
            if c["level"] != level:
                continue
            title = c["title"].replace('"', "'")
            lines.append('    - "' + title + '": concepts/' + c["slug"] + ".md")
    lines.append('  - "Capstone: AI chat app": capstone.md')
    lines.append("  - Contribute: contribute.md")
    lines.append("  - Star on GitHub: " + REPO)
    lines.append("  - Follow on X: https://x.com/intent/follow?screen_name=Dhanush_Nehru")
    return "\n".join(lines) + "\n"


def main():
    if DOCS.exists():
        shutil.rmtree(DOCS)
    (DOCS / "concepts").mkdir(parents=True)
    (DOCS / "assets").mkdir()
    for asset in ASSETS.iterdir():
        shutil.copy(asset, DOCS / "assets" / asset.name)

    concepts = collect_concepts()
    if len(concepts) != 50:
        print("expected 50 concepts, found", len(concepts))
        return 1
    for c in concepts:
        (DOCS / "concepts" / (c["slug"] + ".md")).write_text(build_concept_page(c), encoding="utf-8")
    (DOCS / "index.md").write_text(home_page(concepts), encoding="utf-8")
    (DOCS / "capstone.md").write_text(build_capstone_page(), encoding="utf-8")
    (DOCS / "contribute.md").write_text(contribute_page(), encoding="utf-8")

    base = BASE_CONFIG.read_text(encoding="utf-8")
    CONFIG.write_text(base + "\n" + write_nav(concepts), encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "-f", str(CONFIG), "-d", str(ROOT / "public")],
        cwd=ROOT,
    )
    if result.returncode == 0:
        print("site built into public/")
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
