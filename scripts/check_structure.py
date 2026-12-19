"""Check the repo layout: 50 concept folders, required sections, working links, index entries,
and that demos stay small and use only the standard library."""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ["One-line definition", "Everyday analogy", "Diagram", "How it works", "Trade-offs",
            "Real-world example", "AI-era note", "Common interview questions", "Links"]
MAX_DEMO_LINES = 150


def demo_errors(path: Path) -> list:
    """Return problems with a demo.py or test_demo.py: too long, or importing outside the stdlib."""
    name = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")
    errors = []
    lines = len(text.splitlines())
    if path.name == "demo.py" and lines > MAX_DEMO_LINES:
        errors.append(f"{name}: {lines} lines, the limit for a demo is {MAX_DEMO_LINES}")
    try:
        tree = ast.parse(text, filename=name)
    except SyntaxError as error:
        return errors + [f"{name}: cannot parse ({error.msg}, line {error.lineno})"]
    # Sibling files such as demo.py may be imported by the test next to them.
    local = {p.stem for p in path.parent.glob("*.py")}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            modules = [node.module]
        else:
            continue
        for module in modules:
            top = module.split(".")[0]
            if top not in sys.stdlib_module_names and top not in local:
                errors.append(f"{name}: line {node.lineno} imports '{module}', "
                              "demos must use only the standard library")
    return errors


def main() -> int:
    errors = []
    concepts = sorted(ROOT.glob("easy/*/")) + sorted(ROOT.glob("medium/*/")) + sorted(ROOT.glob("hard/*/"))
    numbers = [int(p.name[:2]) for p in concepts]
    if numbers != list(range(1, 51)):
        errors.append(f"expected concept folders 01..50 in order, found {numbers}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for folder in concepts:
        page = folder / "README.md"
        if not page.exists():
            errors.append(f"missing {page.relative_to(ROOT)}")
            continue
        text = page.read_text(encoding="utf-8")
        for section in SECTIONS:
            if not re.search(rf"^## \d*\.? ?{re.escape(section)}", text, re.M):
                errors.append(f"{page.relative_to(ROOT)}: missing section '{section}'")
        if "```mermaid" not in text:
            errors.append(f"{page.relative_to(ROOT)}: no Mermaid diagram")
        if f"{folder.relative_to(ROOT).as_posix()}/README.md" not in readme:
            errors.append(f"README index does not link to {folder.relative_to(ROOT)}")
        has_demo = (folder / "demo.py").exists()
        if has_demo != (folder / "test_demo.py").exists():
            errors.append(f"{folder.relative_to(ROOT)}: demo.py and test_demo.py must come as a pair")
        for script in ("demo.py", "test_demo.py"):
            if (folder / script).exists():
                errors.extend(demo_errors(folder / script))
    # relative links in all markdown files must point to real files
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts or md.parts[len(ROOT.parts)] in ("site_docs", "public"):
            continue  # generated website files, not repo sources
        for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", md.read_text(encoding="utf-8")):
            if target.startswith(("http", "mailto:")) or target.startswith("../../issues") or "labels/" in target:
                continue
            if not (md.parent / target).resolve().exists():
                errors.append(f"{md.relative_to(ROOT)}: broken link {target}")
    for e in errors:
        print("ERROR:", e)
    print("structure OK" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
