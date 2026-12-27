# 020 · Dlaczego na obręczy potrzebny jest warunek Ptolemeusza

W [019](../019-piec/rodzina.md) dla samego rdzenia wystarczają trójkąty
i test mas. Czy w [dowodzie przez obręcz](../014-obrecz/README.md) też
można pominąć Ptolemeusza, gdy znamy bliższy koniec średnicy dla każdego
wierzchołka? Poniższy przykład wyklucza tę drogę.

**Twierdzenie.** Dla dowolnego nieparzystego $r=2k+1\ge3$ i $t\ge r+1$
istnieje rozkład na $t$ pięciokątów oraz pseudometryka spełniająca
wszystkie testy mas. Dla pewnej średnicy każdy punkt jest ściśle bliżej
jednego z jej końców, każdy cykl ma jedną krawędź jednobarwną, a wśród nich
jest obręcz długości $r$. Mimo tego suma obwodów przekracza
$$
T=4t+(t-1)^2/[4(3t+1)].
$$
Ta pseudometryka łamie nierówność Ptolemeusza. Sam rozkład dopuszcza
wspólny wzór A, B, S. Przykład dotyczy pośredniego kroku dowodu, a nie
hipotezy o niezgodnych sieciach.

## Konstrukcja

Na każdą krawędź $v_iv_{i+1}$ obręczy nakładamy pięciokąt
$(v_i,J_i,K_i,Z_i,v_{i+1})$ o trzech prywatnych wierzchołkach. Indeksy
liczymy modulo $r$. Na obręczy zapisujemy wszystkie $r$ obrotów słowa
$S(AB)^k$. Dla każdego obrotu nadajemy pozostałym punktom pozycje z tabeli.

| $v_i,v_{i+1}$ | $J_i,K_i,Z_i$ |
|---|---|
| A, B | B, A, S |
| B, A | S, A, B |
| S, A | B, A, B |
| B, S | A, B, A |

Pozostałe $t-r$ pięciokątów są osobnymi składowymi z ustalonym wzorem
A, B, A, B, S. Wyróżniamy pierwsze dwa punkty jednej z nich jako $P,Q$.
W każdej tabeli używamy odległości
$D=d(A,B)=35/36$ oraz $d(A,S)=d(B,S)=7/12$.
Wszystkie obwody wynoszą $49/12$, a testy mas wynikają
z [002](../002-cykl/README.md). Uśredniamy tabele. Trójkąty, testy mas
i średnica $D=d(P,Q)$ pozostają w mocy.

W skali $p=d/D$ każdy $v_i$ ma odległość $l=1/2+1/(10r)$ do $P,Q$,
a krawędź obręczy ma długość $1-4/(5r)$. Wśród obrotów występuje
$k$ par AB, $k-1$ par BA i po jednej SA oraz BS przy ustalonym indeksie.
Dlatego w każdym z $J_i,Z_i$ liczba B jest co najmniej tak duża jak
liczba A, a w $K_i$ przeważa A.

Przypiszmy do strony $P$ wszystkie $v_i,K_i$ i pozycje A, S w osobnych
składowych, do strony $Q$ wszystkie $J_i,Z_i$ i pozostałe pozycje B.
Domieszajmy do średniej z wagą $\varepsilon=1/(8t)$ pseudometrykę
tego cięcia o średnicy $D$. Każdy punkt jest teraz ściśle bliżej swojej
strony. Każdy cykl ma cztery krawędzie cięcia i jedną poza nim.
Suma obwodów jest równa
$$
t\cdot\frac{49}{12}-\varepsilon t\cdot\frac7{36}
=T+\frac{7t-3}{12(3t+1)}-\frac7{288}>T.
$$

## Miejsce naruszenia

Dla czwórki $P,Q,v_i,v_{i+1}$ nierówność Ptolemeusza po skróceniu
przez $D^2(1-\varepsilon)$ wymaga
$$
1-\frac4{5r}\le 2l\big((1-\varepsilon)l+\varepsilon\big).
$$
Lewa strona minus prawa wynosi
$$
\frac12-\frac1r-\frac1{50r^2}-2\varepsilon l(1-l)
\ge\frac12-\frac13-\frac1{450}-\frac1{64}>0 .
$$
Do wykluczenia tej konstrukcji wystarcza zatem kontrola czwórek z oboma
końcami średnicy. Dla sumy dwóch metryk drzew spełniającej test mas
działa już [tw. 4 Wang i in.](https://arxiv.org/html/2611.37796v1#S3.Thmtheorem4)
wraz z [010](../010-trzy-klasy/README.md) w przypadku niezgodności.
Przykład wykorzystuje średnią z większej liczby metryk.
