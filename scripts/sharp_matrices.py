#!/usr/bin/env python3
"""Extract the sharp certificate leaf matrices for scripts/CheckMatrices.lean.

Build QuantumNetwork.SharpMatrix first with Lake. Run
lake env lean --run scripts/CheckMatrices.lean OUTPUT to replay the stream.
The optional --kernel flag also proves positivity of each matrix in Lean's kernel.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
from itertools import chain
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
CERTIFICATES = ROOT / "paper" / "v3.0" / "uniform"
sys.path.insert(0, str(CERTIFICATES))

import verify_conflict
import verify_transport
import verify_uniform


def leaf_matrices():
    families = (
        ("potential11", verify_uniform.KINDS, lambda case: verify_uniform.inequalities(case, 11)),
        ("transport", verify_transport.EXPECTED_LEAVES, verify_transport.path_inequalities),
        ("conflict", verify_conflict.CASES, verify_conflict.inequalities),
    )
    for family, cases, inequalities in families:
        with gzip.open(CERTIFICATES / f"{family}.json.gz", "rt", encoding="utf-8") as source:
            trees = json.load(source)
        if set(trees) != set(cases):
            raise ValueError(f"{family}: unexpected certificate cases")
        for case in cases:
            matrices = []

            def record(matrix):
                # Replay assembles the negative definite matrix. Lean checks its negation.
                matrices.append([[-value for value in row[i:]] for i, row in enumerate(matrix)])
                return True

            with patch.object(verify_uniform, "negative_definite", new=record):
                verify_uniform.replay(trees[case], *inequalities(case))
            for index, matrix in enumerate(matrices):
                yield f"{family}/{case}", index, matrix


def write_stream(path, matrices):
    with path.open("w", encoding="ascii", newline="\n") as out:
        for case, index, matrix in matrices:
            coefficients = " ".join(str(value) for value in chain.from_iterable(matrix))
            print(case, index, coefficients, file=out)


def check_in_kernel(matrices, jobs):
    preamble = """import QuantumNetwork.SharpMatrix
open QuantumNetwork.Sharp
set_option maxHeartbeats 8000000
set_option maxRecDepth 8192
set_option Elab.async false
"""
    batch_size = 64
    with TemporaryDirectory(prefix="sharp-matrices-") as directory:
        batches = []
        for start in range(0, len(matrices), batch_size):
            batch = matrices[start:start + batch_size]
            source = Path(directory) / f"Matrices{start}.lean"
            statements = [
                f"-- {case} leaf {index}\n"
                f"example : checkPositive {matrix} = true := by decide +kernel\n"
                for case, index, matrix in batch
            ]
            source.write_text(preamble + "\n".join(statements), encoding="ascii")
            batches.append((source, len(batch)))

        def verify_batch(batch):
            source, count = batch
            subprocess.run(["lake", "env", "lean", "-s262144", str(source)], cwd=ROOT, check=True)
            return count

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            checked = 0
            for count in pool.map(verify_batch, batches):
                checked += count
                print(f"Kernel checked {checked}/{len(matrices)} matrices", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="path for the matrix stream")
    parser.add_argument("--kernel", action="store_true", help="also check with decide +kernel")
    parser.add_argument("--jobs", type=int, default=1, help="parallel Lean processes in kernel mode")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    matrices = list(leaf_matrices())
    write_stream(args.output, matrices)
    if args.kernel:
        check_in_kernel(matrices, args.jobs)


if __name__ == "__main__":
    main()
