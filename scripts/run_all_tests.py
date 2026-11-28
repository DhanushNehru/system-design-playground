"""Run every demo's tests. Each demo folder has demo.py and test_demo.py."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    folders = sorted(p.parent for p in ROOT.glob("*/*/test_demo.py"))
    failed = []
    for folder in folders:
        name = folder.relative_to(ROOT)
        # Each demo runs in its own process, because every folder has a module called demo.
        test = subprocess.run([sys.executable, "-m", "unittest", "test_demo"], cwd=folder,
                              capture_output=True, text=True)
        run = subprocess.run([sys.executable, "demo.py"], cwd=folder, capture_output=True, text=True)
        ok = test.returncode == 0 and run.returncode == 0
        print(("PASS " if ok else "FAIL ") + str(name))
        if not ok:
            failed.append(name)
            print(test.stderr or run.stderr)
    print(f"\n{len(folders) - len(failed)}/{len(folders)} demos passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
