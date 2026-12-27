"""Dodatkowe przedziały z metodą i sprawdzianem 058. Tylko biblioteka standardowa."""

from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

# Używamy funkcji z 058. Pierwotne wiersze sprawdza osobny test.
path = Path(__file__).resolve().parents[1] / "058-srednica-ogolna" / "sprawdz.py"
spec = spec_from_file_location("srednica058", path)
proof = module_from_spec(spec)
spec.loader.exec_module(proof)


def compare(z, left):
    a = 1/(2*left)
    assert z >= 2 >= a and (z-a)**2 <= 2*z*(2-a)**2


for Z, S0 in [('2', '.25'), ('2.05', '.277'), ('2.1', '.2831')]:
    compare(F(Z), F(S0))

ROWS = [
    ('2.294', '0.3', '0.287', 'abc--abdbefg-dfddf'),
    ('2.396', '0.31', '0.3', 'abc--abdbefg--adbbfddf'),
    ('2.473', '0.32', '0.31', 'aaac--ah-ddddi-j-ke-e-keeeee-ee-keeeehl-fkff-h-kkgk-dddd-dgdd--a-ddddbb-ffkfddbf'),
    ('2.55', '0.325', '0.32', 'aaac--bhdi-j-kem--eemefmmhjf-h-k-kekke-ke-ekee-eekedd--bdbbfddbf'),
    ('2.588', '0.326', '0.325', 'aaac--bhdh-jfhjf-h-fmffdd--bdbbfddbf'),
    ('2.596', '0.327', '0.326', 'aaac--bhdh-jfjjf-l-f-feffffdd--bdbbfddbf'),
]
PARAMS = {
    'a': (0, 1, 160, 160, 1, 0, 0),
    'b': (0, 1, 130, 140, 1, 0, 0),
    'c': (0, 1, 150, 150, 1, 0, 0),
    'd': (0, 0, 130, 140, 1, 0, 0),
    'e': (0, 0, 120, 105, 2, 0, 0),
    'f': (0, 0, 120, 120, 1, 0, 0),
    'g': (0, 0, 120, 140, 2, 0, 0),
    'h': (1, 0, 130, 140, 1, 0, 0),
    'i': (1, 0, 140, 160, 1, 0, 0),
    'j': (1, 0, 120, 120, 1, 0, 0),
    'k': (0, 0, 110, 140, 2, 0, 0),
    'l': (1, 0, 120, 105, 2, 0, 0),
    'm': (0, 0, 110, 105, 2, 0, 0),
}

proof.PARAMS = PARAMS
previous = F('.287')
for Z, S, S0, code in ROWS:
    z, s, s0 = map(F, (Z, S, S0))
    assert previous == s0 < s < 1
    compare(z, s0)
    previous = s
    proof.z, proof.s = z, s
    proof.H = s/(1-s)
    proof.U = (1+proof.H)/2
    assert proof.U > F('.7')
    proof.C = 4*s*s/(1-s*s)
    proof.M = ((z+1)*s*s+1/(4*z))/(1-s*s)
    proof.M0 = ((z+1)*s0*s0+1/(4*z))/(1-s0*s0)
    for kappa in [s0*s0/(1-s0*s0), proof.C/4]:
        threshold = (2+(z+1)*kappa+(1+kappa)/(4*z))/3
        assert threshold < 1 and proof.upper(kappa, threshold) < threshold
    # Te wiersze nie używają wariantu 2 z §2 w 058.
    assert all(params[1] in (0, 1) for params in PARAMS.values())
    proof.W, proof.P = F(-2), F(1)
    proof.bins = list(proof.layers())
    tree = iter(code)
    count = sum(proof.check(tri, tree) for tri in proof.triangles())
    assert next(tree, None) is None
    print(f"065 OK: z={Z}, s od {S0} do {S}, liczba trójkątów {count}")
assert previous == F('.327')
