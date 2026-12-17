"""Reproduce the v3 review checks with Python 3.10+ and its standard library."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
here = Path(__file__).resolve().parent
base = here / "cubic"


def run(script, *args):
    print(f"\n--- {script.name} ---", flush=True)
    subprocess.run([sys.executable, "-B", script, *args], cwd=script.parent, check=True)


if __name__ == "__main__":
    # This first check includes the original nine-star verifier.
    run(base / "rigidity.py")
    run(base / "crosscheck.py")
    run(here / "uniform" / "verify_uniform.py")
    run(here / "uniform" / "verify_path.py")
    run(here / "matching" / "verify_matching.py")
    run(here / "packing" / "check_examples.py")
    # These are checks on the listed families, not a metric proof for sizes 7-10.
    run(here / "small" / "verify_small.py", *map(str, range(4, 11)))
    # The original <=6 bound uses these v2 files.
    run(root / "scripts" / "certificates.py")
    print("All finite proof checks passed.")
