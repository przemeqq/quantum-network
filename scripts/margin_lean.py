"""Translate rational six-slot certificates to integer Lean proof inputs."""

from itertools import combinations, permutations
from fractions import Fraction as Q
from pathlib import Path
from core_lean import factor

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = {
    'ten': (Q(3, 2), Q(21, 100), Q(11, 80)),
    'margin': (Q(5, 2), Q(1, 4), Q(3, 20)),
}


def branches(name):
    for i, j in [('-', '-'), ('-', ''), ('', '-'), ('', '')]:
        p = [i + '25:0.30', j + '14:0.30']
        if name == 'margin':
            if not i and not j:
                yield p + ['-03:0.4']
                p += ['03:0.4']
            yield p
        elif i and j:
            for a, code in [('-13:0.41', '05:0.67'), ('13:0.41', '03:0.13')]:
                for sign in ['-', '']:
                    yield p + [a, sign + code]
        elif i:
            yield p + ['-01:0.70']
            yield p + ['01:0.70']
        elif j:
            yield p
        else:
            yield p + ['-03:0.40']
            for a, code in [('-13:0.45', '34:0.70'), ('13:0.45', '34:0.72')]:
                for sign in ['-', '']:
                    yield p + ['03:0.40', a, sign + code]


def lin(terms):
    return '[' + ','.join(f'({e},{k})' for e, k in terms if k) + ']'


def edge(i, j):
    return f'edge {i} {j}'


def assumptions(name, splits):
    a, b, q = FAMILIES[name]
    r = [edge(i, j) for i, j in combinations(range(3), 2)]
    t = [edge(i, j) for i, j in combinations(range(3, 6), 2)]
    bad = (
        [('unit', 400 * q - 900 * (1 + a))]
        + [(e, 400 * a) for e in r]
        + [(e, 400) for e in t]
    )
    bad += [
        (edge(1, 3), -400 * b),
        (edge(0, 3), 400 * b),
        (edge(0, 2), -25),
        (edge(1, 2), 25),
    ]
    extra = {'bad': lin(bad), 'e0': lin([(e, 1) for e in r] + [(e, -1) for e in t])}
    for l, p in enumerate(list(permutations((3, 4, 5)))[1:], 1):
        extra['e' + str(l)] = lin(
            [(edge(i, j), 1) for i, j in enumerate(p)]
            + [(edge(i, i + 3), -1) for i in range(3)]
        )
    for key in splits:
        pair, val = key.split(':')
        sign = -1 if pair[0] == '-' else 1
        extra[key] = lin(
            [(edge(*pair.lstrip('-')), sign * 100), ('unit', -sign * 100 * Q(val))]
        )
    return extra


def module(name, index):
    stem = name + str(index)
    lines = (ROOT / 'certificates' / (stem + '.cert')).read_text().splitlines()
    splits = list(branches(name))[index - 1]
    ctx = assumptions(name, splits)

    def atom(key):
        if key in ctx:
            scale = 400 if key == 'bad' else (100 if ':' in key else 1)
            return f'(.given {list(ctx).index(key)})', scale
        return '(.basic ' + factor(key) + ')', 4 if key.startswith('m') else 1

    rows = []
    for line in lines[3:]:
        c, *args = line.split()
        w = int(c) * 160000
        if len(args) == 2:
            (a, f), (b, g) = map(atom, args)
            assert w % (f * g) == 0
            w //= f * g
            expr = f'.product {a} {b}'
        else:
            (code,) = args
            if code[0] == 's':
                es = ['unit'] + [edge(i, j) for i, j in combinations(range(6), 2)]
                expr = '.sq ' + lin(zip(es, map(int, code[1:].split(','))))
            else:
                expr = (
                    '.'
                    + {'a': 'spread', 'b': 'height', 'p': 'ptolemy'}[code[0]]
                    + ' '
                    + ' '.join(code[1:])
                )
        rows.append(f'({w},{expr})')
    k = 400 * int(lines[0].split()[1])
    module = stem.capitalize()
    previous = (
        name.capitalize() + str(index - 1)
        if index > 1
        else 'MarginCheck'
    )
    return f"""import QuantumNetwork.{previous}

-- Generated from certificates/{stem}.cert by scripts/margin_lean.py.
namespace QuantumNetwork.Polynomial.Margin

def ctx{module} : Assumptions := [
  {(','+chr(10)+'  ').join(ctx.values())}]

private def rows{module} : Table := [
  {(','+chr(10)+'  ').join(rows)}]

set_option maxHeartbeats 80000000 in
set_option maxRecDepth 65536 in
private theorem ok{module} : check ctx{module} rows{module} {k} = true := by
  decide +kernel

theorem leaf{module} {{X : Type}} [Fintype X] {{d : X → X → ℝ}} (h : Admissible d) (f : ℕ → X)
    (hs : Holds (val d f) ctx{module}) (pos : 0 < eval (val d f) (ctx{module}.getD 0 [])) : False :=
  Margin.contradiction h f hs rows{module} {k} (by decide) ok{module} pos

end QuantumNetwork.Polynomial.Margin
"""


if __name__ == '__main__':
    for name in FAMILIES:
        for i, _ in enumerate(branches(name), 1):
            (
                ROOT / 'QuantumNetwork' / (name.capitalize() + str(i) + '.lean')
            ).write_text(module(name, i))


def local_lemma(name):
    a, b, q = FAMILIES[name]
    cases = list(branches(name))
    head = name.capitalize()
    base = assumptions(name, [])
    result = f"""
set_option maxHeartbeats 3000000 in
theorem local{head} {{X : Type}} [Fintype X] {{d : X → X → ℝ}} (h : Admissible d)
    (r s t x y z : X)
    (small : loss d r s t ≤ loss d x y z)
    (c1 : d r x + d s y + d t z ≤ d r x + d s z + d t y)
    (c2 : d r x + d s y + d t z ≤ d r y + d s x + d t z)
    (c3 : d r x + d s y + d t z ≤ d r y + d s z + d t x)
    (c4 : d r x + d s y + d t z ≤ d r z + d s x + d t y)
    (c5 : d r x + d s y + d t z ≤ d r z + d s y + d t x) :
    {q} ≤ loss d x y z + {a} * loss d r s t +
      {b} * (d s x - d r x) + (d r t - d s t)/16 := by
  let f : ℕ → X
    | 0 => r
    | 1 => s
    | 2 => t
    | 3 => x
    | 4 => y
    | _ => z
  unfold loss at *
  by_contra! neg
"""
    for i, form in enumerate(base.values()):
        op = '<' if i == 0 else '≤'
        use = ['neg', 'small', 'c1', 'c2', 'c3', 'c4', 'c5'][i]
        result += f"""  have h{i} : 0 {op} eval (val d f) {form} := by
    simp only [eval_cons, eval_nil, val_edge h{", val_unit" if i==0 else ""}, f]
    push_cast
    linarith only [{use}]
"""
    for idx, code in enumerate(
        sorted(set(s.lstrip('-') for case in cases for s in case))
    ):
        lo = assumptions(name, ['-' + code])['-' + code]
        hi = assumptions(name, [code])[code]
        result += f"""  have split{idx} : 0 ≤ eval (val d f) {lo} ∨
      0 ≤ eval (val d f) {hi} := by
    simp only [eval_cons, eval_nil, val_edge h, val_unit, f]
    push_cast
    by_cases g : 100 * d ({'rstxyz'[int(code[0])]}) ({'rstxyz'[int(code[1])]}) ≤ {int(Q(code.split(':')[1])*100)}
    · left; linarith only [g]
    · right; linarith only [g]
"""
    codes = sorted(set(s.lstrip('-') for case in cases for s in case))

    def go(pre, pad):
        if pre in cases:
            i = cases.index(pre) + 1
            terms = (
                ['h0.le', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']
                + ['a' + str(j) for j in range(len(pre))]
                + ['True.intro']
            )
            return pad + f"exact leaf{head}{i} h f ⟨{', '.join(terms)}⟩ h0\n"
        tests = {p[len(pre)].lstrip('-') for p in cases if p[: len(pre)] == pre}
        (test,) = tests
        return (
            pad
            + f"rcases split{codes.index(test)} with a{len(pre)}|a{len(pre)}\n"
            + ''.join(
                pad + '· ' + go(pre + [s + test], pad + '  ').lstrip()
                for s in ['-', '']
            )
        )

    return result + go([], '  ')


def local_module():
    return (
        ''.join(
            f'import QuantumNetwork.{n.capitalize()}{i}\n'
            for n in FAMILIES
            for i, _ in enumerate(branches(n), 1)
        )
        + """
-- Generated by scripts/margin_lean.py. Every split covers both weak signs.
namespace QuantumNetwork.Labels
open Polynomial Polynomial.Margin

noncomputable def loss {X : Type} (d : X → X → ℝ) (x y z : X) :=
  9/4 - (d x y + d x z + d y z)
"""
        + ''.join(local_lemma(n) for n in FAMILIES)
        + "\nend QuantumNetwork.Labels\n"
    )


if __name__ == '__main__':
    (ROOT / 'QuantumNetwork/LocalBounds.lean').write_text(local_module())
