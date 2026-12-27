"""Wymierne punkty w modelach DD przy x=7 i JJ przy x=5."""

from sprawdz import F, b, q, u, build

n = 7
L = F(11, 3)
H = q(200)
k = F("0.0271")
M = (L+1)*k + (1+k)/(4*L)
x = [F(0)]*36
x[:4] = [F("0.0993")]*4
x[4:8] = [F("0.21")]*4
for i in [8, 15, 22]:
    x[i] = F("0.0465")
x[29:] = [q(152)]*3 + [F("0.01548"), k, F(1), M]


def value(row):
    return sum(a*x[i] for i, a in row.items())


def main():
    m = b.Neighbours(n, H, "dd", L, L)
    m.mins = m.maxs = x[4:8]
    D, K, U, W = m.D, m.k, m.U, m.M
    # Warunek u=F'(x) zastępujemy założeniami dla lewego końca x=7.
    rows = [
        n*D-W, K-q(72)*U, W-q(415)*U,
        (L+1)*K+(U+K)/(4*L)-W, W-(L+1)*K-(U+K)/(4*L),
        W-D-4*K-u(L)*(U+K), (U+K)/(L*(L+1))+4*K-W+D,
        W-H*U,
    ]
    rows += m.b[13:] + m.cuts()
    # Testy szerokości z 036, §2 przy A w [0.330, 0.331].
    for Z in m.Z + [F(3), L]:
        dz = D+(Z+1)*K+(U+K)/(4*Z)-W
        for flag in [True, False]:
            lower = b.base036.width(Z, H, q(330), q(331), flag)
            rows.append(lower*U-Z*dz-(0 if flag else (Z-2)*H*F(9,7)/8*(W+2*D)))
    if any(v < 0 for v in x) or any(value(row) > 0 for row in rows):
        raise ValueError("Punkt nie spełnia ograniczeń")
    if value(m.true_c) != F(3589, 3300000):
        raise ValueError("Nieoczekiwana wartość celu")
    print(f"064. Punkt DD spełnia {len(rows)} nierówności, cel wynosi {value(m.true_c)}.")


def stationary():
    z = F(4)
    m = build("jj", 5, H, z, z)
    K = F("0.02125")
    v = [F(0)]*36
    v[1] = v[2] = F("0.01093")
    v[5] = v[6] = F("0.015")
    v[15] = F("0.000123")
    v[8] = v[9] = v[22] = v[23] = F("0.00532")
    v[11] = v[24] = F("0.00407")
    v[16] = v[26] = F("0.00532")
    v[29:] = [F("0.16455"), F("0.02173"), F("0.16455"),
              K-(1+K)/64, K, F(1), 5*K+(1+K)/16]
    m.mins = m.maxs = v[4:8]
    rows = m.b + m.cuts()

    def evaluate(row):
        return sum(a*v[i] for i, a in row.items())

    if any(w < 0 for w in v) or any(evaluate(row) > 0 for row in rows):
        raise ValueError("Punkt JJ nie spełnia ograniczeń")
    if evaluate(m.true_c) != F(281, 3200000):
        raise ValueError("Nieoczekiwana wartość celu dla JJ")
    print(f"064. Punkt JJ spełnia {len(rows)} nierówności, cel wynosi {evaluate(m.true_c)}.")


if __name__ == "__main__":
    main()
    stationary()
