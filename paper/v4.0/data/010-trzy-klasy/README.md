# 010 · H10 · Ostra poprawka dla trzech klas i do pięciu punktów

## Twierdzenie

Weźmy dowolną niepustą skończoną rodzinę prostych cykli nieparzystych $C_j$ o długościach
$n_j\ge5$ i dodatnich wagach $\lambda_j$. Dopuszczamy różne długości, wspólne
wierzchołki i wspólne krawędzie. Waga krawędzi jest sumą wag cykli, które ją
zawierają. Piszemy

$$
t=\sum_j\lambda_j,\qquad W=\sum_j\lambda_j n_j,\qquad X=W-2t\ge3t.
$$

Niech $\beta$ będzie najmniejszą łączną wagą cykli, które trzeba usunąć,
aby pozostałe miały wspólne kolorowanie A, B, S z jedną pozycją S na cykl
i naprzemienną ścieżką A, B po jej usunięciu. Zachodzi

$$
\boxed{\displaystyle
L_3(G,w)\le W-t+\frac{(t-\beta)^2}{4(X+\beta)}.} \tag{1}
$$

Tutaj $L_3$ to najlepszy wynik osiągalny przy podziale na trzy klasy, według
[Wang i in., §2.2](https://arxiv.org/html/2611.37796v1#S2.SS2). Jest to także
największa suma długości przy dopuszczeniu **co najwyżej pięciu** pozycji
w ilorazie przez odległość zero. Równość obu maksimów wynika z ich
[tw. 8](https://arxiv.org/html/2611.37796v1#Thmtheorem8). W jedną stronę
twierdzenie obejmuje każdą taką tabelę. W drugą stronę wystarczą trzy punkty.

W szczególności dla $t$ rozłącznych krawędziowo cykli jednakowej nieparzystej
długości $n\ge5$ o wadze 1 bez wspólnego wzoru otrzymujemy

$$
L_3(G)\le t(n-1)+\frac{(t-1)^2}{4(t(n-2)+1)}. \tag{2}
$$

Jest to dokładne maksimum w tej klasie dla wszystkich nieparzystych $n\ge7$
i $t\ge2$ oraz dla $n=5$ i $t\ge3$. Dla dwóch pięciokątów maksimum wynosi 8.
[Późniejszy dowód 045](../045-wzor/README.md) wyklucza przekroczenie
(2) w pełnej relaksacji ptolemejskiej. Ewentualne przekroczenie ogólnej
granicy (1) w tej relaksacji wymaga co najmniej sześciu różnych pozycji.

## Dowód (1)

Dla wag pomiędzy klasami uporządkowanych jako $p\ge q\ge r\ge0$ używamy
wzoru (2.6) Wang i in.

$$
U(p,q,r)=p+q+\frac{[r^2-(p-r)(q-r)]_+^2}{4pqr}\quad(r>0),
\qquad U(p,q,0)=p+q .
$$

Funkcja jest symetryczna, wypukła i niemalejąca w każdej zmiennej. Jest
maksimum form liniowych o nieujemnych współczynnikach z dopuszczalnych
trójkątów. Przy ustalonej sumie wzrost największej i zmniejszenie
najmniejszej składowej nie zmniejszają $U$. To własność majoryzacji,
użyta także w [stwierdzeniu 12 Wang i in.](https://arxiv.org/html/2611.37796v1#Thmtheorem12).

Ustalmy dowolny podział. Barwy A i B wybieramy tak, że ich łączna waga
krawędzi między klasami wynosi $p$. Niech $b$ będzie sumą wag cykli
z co najmniej jedną krawędzią jednobarwną. Piszemy $R=t-b$. Wśród cykli
pozostałych niech $c$ będzie sumą wag tych, które mają co najmniej dwie
pozycje S. Każdy cykl z właściwym kolorowaniem musi mieć wszystkie trzy
rodzaje krawędzi. W przeciwnym razie obchodziłby graf dwudzielny w nieparzystej
liczbie kroków. Po usunięciu cykli zliczonych przez $b$ i $c$ kolorowanie
jest zgodne. Stąd

$$
\beta\le b+c,\quad p+q+r\le W-b,\quad r\ge R,\quad q+r\ge 2R+2c .
$$

Ostatnia nierówność liczy krawędzie przy pozycjach S w cyklach właściwych.
Gdy $R=0$, otrzymujemy od razu $U\le W-t$. Dla $R>0$ kładziemy
$h=\min(c,R/2)$ i

$$
P=X+b-2h,\qquad Q=R+2h .
$$

Mamy $P\ge2R\ge Q\ge R$, bo $X\ge3t$ i $2h\le R$.
Po zwiększeniu $p$ o ewentualny niedobór sumy do $W-b$ największa składowa
nadal nie przekracza $P$. Najmniejsza jest co najmniej $R$.
Trójka $(P,Q,R)$ ma sumę $W-b$ i majoryzuje otrzymaną trójkę.
Ponieważ $P+Q=W-t$, zachodzi

$$
U(p,q,r)\le W-t+\frac{[R^2-2h(P-R)]_+^2}{4PR(R+2h)}.
$$

Dla $h=R/2$ składnik ułamkowy znika, bo $P\ge2R$.
W przeciwnym razie $h=c$, a

$$
[R^2-2c(P-R)]_+\le R(R-2c),\qquad
P(R+2c)\ge R(P+3c).
$$

Ułamek jest co najwyżej

$$
\frac{(R-2c)^2}{4(P+3c)}\le
\frac{(t-b-c)^2}{4(X+b+c)}\le
\frac{(t-\beta)^2}{4(X+\beta)} .
$$

Ostatni krok korzysta z monotoniczności funkcji $(t-z)^2/(X+z)$ na
$[0,t]$. Dowód działa również dla wag niewymiernych, bez zaokrąglania.

## Osiągalność

Przy jednakowych wagach i $n\ge7$ weźmy $\beta$ rozłącznych kopii
[niezgodnej pary z §6](../005-nieparzyste/README.md). Jeżeli $t\ge2\beta$,
dołączmy $t-2\beta$ dalszych cykli. Można utożsamić po jednym wierzchołku
o barwie A z każdej kopii, aby uzyskać graf spójny. Z każdej pary trzeba
usunąć co najmniej jeden cykl i usunięcie drugiego w każdej wystarcza.
Łącznie mamy wagi $(X+\beta,t-\beta,t-\beta)$ oraz $\beta$ krawędzi
jednobarwnych. Wartość $U$ jest prawą stroną (1). Przypadek $\beta=0$
uzyskujemy, łącząc dowolną liczbę zgodnych cykli w wierzchołku A.

Przy $n=5$ i $t\ge3\beta$ robimy to samo z
[trójką pięciokątów](../005-nieparzyste/pieciokaty.md). Usunięcie pierwszego
cyklu wystarcza, a konieczność usunięcia co najmniej jednego wynika z $K_4$.
Przy $n=5,t=2$ wartości z tabeli w tym samym pliku osiągają podziały na
co najwyżej trzy klasy.

Przy niezgodności $\beta\ge1$. Ustawienie $\beta=1$ w osiągalnych
konstrukcjach daje zatem dokładną wartość maksimum z (2).
W [005](../005-nieparzyste/README.md) i [011](../011-zachlanne/README.md)
dodatkowe argumenty rozstrzygają dla długich cykli przypadek nieograniczonej
liczby pozycji. [Sprawdzian](sprawdz.py) kontroluje 87 194 profile liczbowe.
