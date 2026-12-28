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
SECOND = ("diameter", "mixed", "long", "short", "rims", "blocks",
          "trees", "choices", "support", "paths", "triples")
PAPER_II = {"051", "054", "058", "065", "066", "067", "072"}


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
    if len(expected) != 96:
        raise ValueError("Expected 96 proof inputs")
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


def replay(files, lean, *, lean_only=False, independent=False, paper_ii=False):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    env.pop("PYTHONOPTIMIZE", None)
    if lean:
        libraries = sorted((ROOT / ".lake/packages").glob("*/.lake/build/lib/lean"))
        if not libraries:
            raise ValueError("Build or fetch the pinned Mathlib dependencies first")
        env["LEAN_PATH"] = os.pathsep.join(map(str, libraries))
    primary = [path for path in files if path.suffix == ".py"]
    formal = [path for path in files if path.suffix == ".lean"]
    if len(primary) != 67 or len(formal) != 5:
        raise ValueError("Incomplete set of proof checks")
    if paper_ii:
        primary = [p for p in primary if p.relative_to(DATA).parts[0][:3] in PAPER_II]
        if len(primary) != len(PAPER_II):
            raise ValueError("Incomplete set of diameter and mixed checks")
    jobs = [] if lean_only else primary
    if independent:
        chosen = ("diameter", "mixed") if paper_ii else SECOND
        jobs = [HERE / "independent" / f"{stem}.py" for stem in chosen]
    if lean:
        jobs.extend(formal)
    start = perf_counter()
    reports = 0
    for number, path in enumerate(jobs, 1):
        is_lean = path.suffix == ".lean"
        command = ([lean, "-s262144", path.name] if is_lean else
                   [sys.executable, "-B", "-X", "utf8", path.name])
        name = path.relative_to(HERE).as_posix()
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
    if lean and reports != 45:
        raise ValueError(f"Expected 45 axiom reports, got {reports}")
    if lean:
        print(f"Inspected {reports} Lean axiom reports.")
    print(f"Passed {len(jobs)} checks in {perf_counter() - start:.2f} s.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--files-only", action="store_true", help="check the input manifest only")
    mode.add_argument("--lean", metavar="PATH", type=Path,
                      help="also check five Lean files with the pinned Lean executable")
    mode.add_argument("--independent", action="store_true",
                      help="run the second implementations instead of the primary programs")
    parser.add_argument("--lean-only", action="store_true",
                        help="with --lean PATH, omit the primary Python checks")
    parser.add_argument("--paper-ii", action="store_true",
                        help="run only the Python checks used for the stand-alone packing paper")
    args = parser.parse_args()
    if args.lean_only and not args.lean:
        parser.error("--lean-only requires --lean PATH")
    if args.paper_ii and (args.lean or args.files_only):
        parser.error("--paper-ii selects primary or independent Python checks only")
    if args.lean and (not args.lean.is_absolute() or not args.lean.is_file()):
        parser.error("--lean requires an absolute path to the Lean executable")
    if not __debug__:
        parser.error("Enable assertions. Do not use -O or PYTHONOPTIMIZE.")
    try:
        files = inventory()
        if not args.files_only:
            replay(files, args.lean, lean_only=args.lean_only,
                   independent=args.independent, paper_ii=args.paper_ii)
    except (OSError, ValueError) as error:
        sys.exit(f"FAILED: {error}")


if __name__ == "__main__":
    main()
