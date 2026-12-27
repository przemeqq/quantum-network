"""Replay the v4 cycle certificates with the Python 3.10+ standard library."""

import argparse
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess
import sys
from time import perf_counter


HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
ROOT = HERE.parents[1]
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def inventory():
    """Check all proof inputs before running any script, including the Lean sources."""
    files = sorted(path for path in DATA.rglob("*")
                   if path.suffix in {".py", ".lean", ".gz", ".txt", ".json"})
    expected = {}
    for line in (HERE / "inputs.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if name in expected or not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError(f"Invalid manifest entry for {name}")
        expected[name] = digest
    if not expected or not files:
        raise ValueError("Empty manifest or data directory")
    for path in files:
        name = path.relative_to(HERE).as_posix()
        if sha256(path.read_bytes()).hexdigest() != expected.pop(name, None):
            raise ValueError(f"Missing digest or mismatched content for {name}")
    if expected:
        raise ValueError(f"Missing files: {sorted(expected)}")
    print(f"Verified the SHA-256 digests of {len(files)} proof inputs.", flush=True)
    return files


def audit_axioms(path, log):
    text = path.read_text(encoding="utf-8")
    targets = re.findall(r"^\s*#print[ \t]+axioms[ \t]+(\S+)", text, re.MULTILINE)
    reports = re.findall(
        r"^'([^\n]+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",
        log, re.MULTILINE,
    )
    if "declaration uses 'sorry'" in log:
        raise ValueError("Lean reported a declaration using sorry")
    if not targets or len(targets) != len(reports):
        raise ValueError("Unexpected number of axiom reports")
    for target, (name, axioms) in zip(targets, reports):
        if name != target and not name.endswith("." + target):
            raise ValueError(f"Expected a report for {target}, got {name}")
        extra = set(axioms.replace(",", " ").split()) - AXIOMS
        if extra:
            raise ValueError(f"Unexpected axioms for {name}: {sorted(extra)}")
    return len(targets)


def replay(files, lean):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    env.pop("PYTHONOPTIMIZE", None)
    if lean:
        libraries = sorted((ROOT / ".lake/packages").glob("*/.lake/build/lib/lean"))
        if not libraries:
            raise ValueError("Build or fetch the pinned Mathlib dependencies first")
        env["LEAN_PATH"] = os.pathsep.join(map(str, libraries))
    jobs = [path for path in files if path.suffix == ".py"]
    if lean:
        jobs.extend(path for path in files if path.suffix == ".lean")
    if len(jobs) != (71 if lean else 67):
        raise ValueError("Incomplete set of proof checks")
    start = perf_counter()
    reports = 0
    for number, path in enumerate(jobs, 1):
        is_lean = path.suffix == ".lean"
        command = ([lean, "-s262144", path.name] if is_lean else
                   [sys.executable, "-B", "-X", "utf8", path.name])
        name = path.relative_to(DATA).as_posix()
        print(f"[{number}/{len(jobs)}] {name}", end=" ", flush=True)
        before = perf_counter()
        result = subprocess.run(command, cwd=path.parent, env=env, encoding="utf-8",
                                errors="replace", stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        if result.returncode:
            print(result.stdout)
            raise ValueError(f"{name} exited with code {result.returncode}")
        if is_lean:
            reports += audit_axioms(path, result.stdout)
        print(f"OK ({perf_counter() - before:.2f} s)", flush=True)
    if lean and reports != 40:
        raise ValueError(f"Expected 40 axiom reports, got {reports}")
    if lean:
        print(f"Inspected {reports} Lean axiom reports.")
    print(f"Passed {len(jobs)} checks in {perf_counter() - start:.2f} s.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--files-only", action="store_true", help="check the input manifest only")
    mode.add_argument("--lean", metavar="PATH", type=Path,
                      help="also check four Lean files with the pinned Lean executable")
    args = parser.parse_args()
    if args.lean and (not args.lean.is_absolute() or not args.lean.is_file()):
        parser.error("--lean requires an absolute path to the Lean executable")
    if not __debug__:
        parser.error("Enable assertions. Do not use -O or PYTHONOPTIMIZE.")
    try:
        files = inventory()
        if not args.files_only:
            replay(files, args.lean)
    except (OSError, ValueError) as error:
        sys.exit(f"FAILED: {error}")


if __name__ == "__main__":
    main()
