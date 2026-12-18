"""Reproduce the v3 Lean checks, including the two separate finite computations."""

from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
import tempfile

import small_lean

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "scripts/AuditSharp.lean"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def run(*args, capture=False, env=None):
    print("+", *args, flush=True)
    return subprocess.run(
        args, check=True, cwd=ROOT, text=True, encoding="utf-8", env=env,
        stdout=subprocess.PIPE if capture else None,
    ).stdout


def audit():
    names = re.findall(r"^#print axioms (QuantumNetwork\.\S+)$",
                       AUDIT.read_text(encoding="utf-8"), flags=re.M)
    if "QuantumNetwork.Sharp.cStar" not in names or len(set(names)) != len(names):
        raise ValueError("Incomplete or duplicate audit targets")
    log = run("lake", "env", "lean", "-s262144", AUDIT, capture=True)
    audit_reports(log, names, ALLOWED)


def audit_reports(log, names, allowed):
    print(log)
    flat = " ".join(log.split())
    for name in names:
        prefix = f"'{name}' "
        if flat.count(prefix) != 1:
            raise ValueError(f"{name}: expected one axiom report")
        report = flat.split(prefix, 1)[1]
        if report.startswith("does not depend on any axioms"):
            continue
        part = re.match(r"depends on axioms: \[([^\]]*)\]", report)
        if not part or not set(part.group(1).split(", ")) <= allowed:
            raise ValueError(f"{name}: {report[:200]}")
    print(f"Checked logical dependencies of {len(names)} Lean theorems.")


def result(directory):
    # Add the compiled proof to the dependency search path provided by Lake.
    env = run("lake", "env", sys.executable, "-c",
              "import os; print(os.environ['LEAN_PATH'])", capture=True).strip()
    log = run("lean", "-s262144", "scripts/SharpResult.lean", capture=True,
              env={**os.environ, "LEAN_PATH": str(directory) + os.pathsep + env})
    names = ["QuantumNetwork.Sharp.Compiled." + t for t in
             ("exactMinimum", "exactConstant", "uniform", "refinement", "tensor", "tensorStrict")]
    audit_reports(log, names, ALLOWED | {"Lean.ofReduceBool", "Lean.trustCompiler"})


def compiled(directory):
    # Build outside the source tree. Only this small module uses native_decide.
    source = directory / "SharpCompiled.lean"
    shutil.copyfile(ROOT / "scripts/SharpCompiled.lean", source)
    run("lake", "env", "lean", "-s262144", "-R", directory,
        "-o", directory / "SharpCompiled.olean", source)
    result(directory)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active.")
    os.environ.setdefault("LEAN_NUM_THREADS", "2")
    for index in range(1, 5):
        path = ROOT / f"QuantumNetwork/Small{index}.lean"
        if path.read_text(encoding="utf-8") != small_lean.module(index):
            raise ValueError(f"{path.name}: source mismatch")
    # Limit peak memory on small runners. The templates use exact kernel reduction.
    for target in ("Core10", "Core7", "Bridge", "Ten12", "Margin5", "Small1",
                   "Small2", "Small3", "Small4", "SharpConclusion"):
        run("lake", "build", "QuantumNetwork." + target)
    run("lake", "build", "sharpReplay")
    audit()
    run(sys.executable, "-B", "scripts/certificates.py")
    run("lake", "env", "lean", "-s262144", "--run", "scripts/CheckSmall.lean")
    with tempfile.TemporaryDirectory(prefix="sharp-") as directory:
        stream = Path(directory) / "qnsharp.stream"
        run(sys.executable, "-B", "scripts/sharp_roots.py", "--stream", stream)
        run("lake", "exe", "sharpReplay", stream)
        compiled(Path(directory))
    print("Sharp reduction and finite checks passed.")


if __name__ == "__main__":
    main()
