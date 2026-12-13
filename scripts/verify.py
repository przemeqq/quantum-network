"""Reproduce the two independent checks and audit the Lean theorem dependencies."""
from pathlib import Path
import subprocess
import sys
import re
import generate

root = Path(__file__).resolve().parents[1]


def run(*cmd, capture=False):
    return subprocess.run(cmd, cwd=root, text=True, check=True,
                          stdout=subprocess.PIPE if capture else None).stdout


if not __debug__:
    raise RuntimeError('Run without -O so assertions are active.')
for name, text in [('Petersen', generate.petersen()), ('Obstruction', generate.obstruction())]:
    assert (root / 'QuantumNetwork' / f'{name}.lean').read_text() == text, name
run(sys.executable, 'scripts/check.py')
run(sys.executable, 'scripts/sharpened.py')
run('node', 'scripts/grouping.cjs')
run('lake', 'build')
audit = run('lake', 'env', 'lean', 'QuantumNetwork.lean', capture=True)
print(audit)
allowed = {'propext', 'Classical.choice', 'Quot.sound'}
for name in ['obstruction', 'lineGraph', 'score_eq_sum', 'petersen', 'bounds', 'originalBound',
             'Space.colourOfSmall', 'Space.uniformGap', 'uniformBound', 'uniformEighth',
             'strongGapFactor', 'gapFactor', 'Example.bound',
             'improvedUniformBound', 'improvedBounds', 'Example.sevenFeasible',
             'Example.sevenScore', 'Example.sevenLower', 'Example.ceiling', 'threeClassBarrier']:
    line, = [s for s in audit.splitlines() if f"'QuantumNetwork.{name}'" in s]
    if line.endswith('does not depend on any axioms'):
        continue
    axioms = re.search(r'depends on axioms: \[(.*)\]$', line)
    assert axioms and set(axioms[1].split(', ')) <= allowed and name != 'obstruction', line
print("PASS: generated sources, independent graph check, grouping and Lean axiom audit.")
