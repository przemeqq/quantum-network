"""Reproduce the independent checks and audit the Lean theorem dependencies."""

from pathlib import Path
import subprocess
import sys
import re
import generate
import core_lean
import margin_lean
import label_lean

root = Path(__file__).resolve().parents[1]


def run(*cmd, capture=False):
    return subprocess.run(
        cmd,
        cwd=root,
        text=True,
        check=True,
        stdout=subprocess.PIPE if capture else None,
    ).stdout


if not __debug__:
    raise RuntimeError('Run without -O so assertions are active.')
for name, text in [
    ('Petersen', generate.petersen()),
    ('Obstruction', generate.obstruction()),
]:
    assert (root / 'QuantumNetwork' / f'{name}.lean').read_text() == text, name
for n in (7, 10):
    assert (root / 'QuantumNetwork' / f'Core{n}.lean').read_text() == core_lean.module(
        f'core{n}'
    )
assert (root / 'QuantumNetwork/Bridge.lean').read_text() == core_lean.module('small0')
for family in margin_lean.FAMILIES:
    for index, _ in enumerate(margin_lean.branches(family), 1):
        name = family.capitalize() + str(index)
        assert (
            root / 'QuantumNetwork' / f'{name}.lean'
        ).read_text() == margin_lean.module(family, index), name
for name, source in [
    ('LocalBounds', margin_lean.local_module),
    ('StarColour', label_lean.all_deletions),
    ('PetersenUpper', label_lean.produce),
]:
    assert (root / 'QuantumNetwork' / f'{name}.lean').read_text() == source(), name
run(sys.executable, 'scripts/check.py')
run(sys.executable, 'scripts/sharpened.py')
run(sys.executable, 'scripts/certificates.py')
run(sys.executable, 'scripts/margins.py')
run(sys.executable, 'scripts/cubic.py')
run(sys.executable, 'scripts/interpolate.py')
run('node', 'scripts/grouping.cjs')
# Serialize the large kernel reductions on a clean build.
run('lake', 'build', 'QuantumNetwork.Core10')
run('lake', 'build', 'QuantumNetwork.Core7')
run('lake', 'build', 'QuantumNetwork.Bridge')
run('lake', 'build', 'QuantumNetwork.Ten12')
run('lake', 'build')
audit = run('lake', 'env', 'lean', 'QuantumNetwork.lean', capture=True)
print(audit)
allowed = {'propext', 'Classical.choice', 'Quot.sound'}
for name in [
    'obstruction',
    'lineGraph',
    'score_eq_sum',
    'petersen',
    'bounds',
    'originalBound',
    'Space.colourOfSmall',
    'Space.uniformGap',
    'uniformBound',
    'uniformEighth',
    'strongGapFactor',
    'gapFactor',
    'Example.bound',
    'improvedUniformBound',
    'improvedBounds',
    'Example.sevenFeasible',
    'Example.sevenScore',
    'Example.sevenLower',
    'Example.ceiling',
    'threeClassBarrier',
    'core7',
    'core10',
    'Example.exactSeven',
    'uniformThreeSixteenths',
    'Labels.localTen',
    'Labels.localMargin',
    'Labels.uniformLarge',
    'Potential.threeTriangles',
    'Potential.admissibleSumLoss_gt_large',
    'Potential.minSumLoss_gt_interpolated',
    'Labels.twoPairBound',
    'Labels.petersenUpper',
    'boundsV2',
    'small0',
    'Labels.deleteStar',
    'Labels.parity',
    'Labels.cubicBound',
]:
    (line,) = [s for s in audit.splitlines() if f"'QuantumNetwork.{name}'" in s]
    if line.endswith('does not depend on any axioms'):
        continue
    axioms = re.search(r'depends on axioms: \[(.*)\]$', line)
    assert (
        axioms and set(axioms[1].split(', ')) <= allowed and name != 'obstruction'
    ), line
print(
    "PASS: generated sources, independent graph check, grouping and Lean axiom audit."
)
