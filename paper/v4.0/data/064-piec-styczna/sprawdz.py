"""Weryfikacja rozszerzenia 060 na niższe ilorazy."""
from fractions import Fraction as F
import gzip, json
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location("ciagle060", Path(__file__).resolve().parents[1] / "060-piec-ciagle" / "sprawdz.py")
b = module_from_spec(spec)
spec.loader.exec_module(b)
V, q = b.V, b.q


def u(L):
    return 1/(2*L) - 3/(4*L*L)


def update(m, n, H):
    """Zamień wiersze z ograniczeniami na k, M i stratę z 060."""
    U, M, D, k = m.U, m.M, m.D, m.k
    a, z = m.L, m.high
    main = m.b[13:]
    if main[0] != m.h[1] - m.h[0]:
        raise ValueError("Zmienił się układ nierówności w 060")
    rows = [n*D-M, k-q(45)*U, M-q(300)*U, D-q(30)*U]
    # Zachowaj dolne i górne granice z §4 pracy 060.
    rows += m.b[3:6] + m.b[9:11]
    rows += [M-D-4*k-u(a)*(U+k), u(z)*(U+k)+4*k-M+D]
    rows += [M-q(200)*U if H == q(200) else q(200)*U-M]
    if n in (5, 6) and m.mode == 'dj':
        # Dodatkowe przeniesienia mas na j, j' w cyklu blokującym.
        rho = V({26: F(2)})
        EE = V({29: F(1)})
        U0 = (1+H)/2
        for r in map(q, [600, 900, 1200, 1500, 1700, 1900]):
            for s in map(q, [0, 200, 400, 600, 800]):
                if r+s > a or r+(a-1)*U0 > a:
                    continue
                expr = EE-M-r*s*rho/a
                for (g, l, loss), w in zip(m.inter, (r, s)):
                    beta = min(w, U0*(a-1), a-w)
                    c = beta - w*(1-U0+w)
                    expr += (w-U0)*g + loss + c*g/(a if c < 0 else z) - (w*w+beta*H)*(l-g)/a
                rows.append(expr)
    m.b = rows + main


def build(mode, n, H, low, high):
    cls = b.Neighbours if mode.startswith('d') else b.Blocked
    m = cls(n, H, mode, low, high)
    if mode.startswith("d"):
        update(m, n, H)
    else:
        for i in m.models:
            update(i, n, H)
        m.b = list(m.transform(True))
    return m


intervals = [(6, F(11,3), F(19,5), q(253)), (7, F(7,2), F(11,3), q(246))]


def constants():
    for n, low, high, H in intervals:
        s = F(1,3) - 1/(2*high)
        k = s**2/(1-s**2)
        M = (high+1)*k + (1+k)/(4*high)
        D = (high-3)*(k-(1+k)/(4*high*high))
        M3 = 4*k+(1+k)/12
        D3 = (1+k)*(F(1,12)-u(high))
        bounds = [
            high == 3+F(4,n-1), u(low) >= u(high), s/(1-s) < H,
            k < q(45), M < q(300), D < q(30),
            3*D3 < q(110)**2, 1-H > 2*q(110),
            3*D3+(M3+2*D3)**2/8 < q(200)**2,
            2*q(300)-H > 2*q(110),
        ]
        if not all(bounds):
            raise ValueError("Błąd w oszacowaniu stałych")


def main():
    constants()
    with gzip.open(Path(__file__).with_name('wagi.json.gz'), 'rt', encoding='utf8') as f:
        proofs = json.load(f)
    total = 0
    for n, low, high, upper in intervals:
        for H in (q(200), upper):
            for mode in b.modes:
                key = f'{mode}_{n}_{int(H*1000)}_inside'
                m = build(mode, n, H, low, high)
                try:
                    total += m.run(proofs.pop(key))
                except ValueError as ex:
                    raise ValueError(key) from ex
    if proofs:
        raise ValueError("Nadmiarowe drzewa")
    print(f"064. Potwierdzono {total} liści w {2*len(b.modes)*len(intervals)} drzewach.")


if __name__ == "__main__":
    main()
