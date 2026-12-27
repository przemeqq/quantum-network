# 027 · Trzy pięciokąty

**Twierdzenie.** Dla grafu prostego z niezgodnym rozkładem na trzy
rozłączne krawędziowo pięciokąty zachodzi
$$
\kappa_{\rm P}(G)\le T(3)=121/10.
$$
Równość osiąga [spójny rdzeń z 019](../019-piec/rodzina.md) dla $m=t=3$.
Najmniejsza strata względem $3\cdot49/12$ wynosi zatem $3/20$.

Dowód korzysta z [certyfikatu](certyfikat.json) i [sprawdzianu](sprawdz.py)
na liczbach całkowitych. Uruchom z katalogu głównego

    python -B -X utf8 paper/v4.0/data/027-trzy-pieciokaty/sprawdz.py

Wystarczy Python od wersji 3.10 z biblioteką standardową.

## 1. Sprowadzenie do 12 przypadków

Przypuśćmy, że suma obwodów przekracza $121/10$. Przyjmijmy oznaczenia
z [019](../019-piec/README.md). Barwa punktu to bliższy koniec średnicy
$D=d(P,Q)>0$. Remisy rozstrzygamy zawsze tak samo. Każdy cykl ma jedną
krawędź jednobarwną. Zapisujemy go jako $(c,j,y,j',d)$, z końcami $c,d$
tej krawędzi. Wśród trzech pozycji wewnętrznych $y$ ma barwę $c$,
zaś $j,j'$ mają barwę przeciwną. Piszemy
$$
p=d/D,\qquad k=1/D-1,\qquad
\ell_i=\min(p_{iP},p_{iQ}),\quad t_i=1-\max(p_{iP},p_{iQ}),\quad
h_i=\ell_i-t_i,\qquad x_i=\ell_i+t_i.
$$
Mamy $0\le t_i\le\ell_i$, $x_i\le1$.

Niech $H$ składa się z trzech krawędzi jednobarwnych. Wierzchołek
zablokowany występuje na pozycji wewnętrznej któregoś cyklu. Jeżeli $H$
jest dwudzielny i w każdej składowej wszystkie blokady leżą po jednej
stronie, barwa S na drugiej stronie daje zgodność. Rzeczywiście,
w każdym pięciokącie wybieramy dokładnie jeden koniec krawędzi
jednobarwnej i nie ruszamy pozycji wewnętrznych. Zatem występuje
trójkąt albo prosta nieparzysta ścieżka między blokadami.

W każdym przypadku rozróżniamy tylko wskazane niżej wystąpienia wspólnych
wierzchołków. Pozostałe można zapisać osobno. Ich odległość nadal może
wynosić zero. Przy testach mas sumujemy masy wystąpień tego samego punktu.
Każdemu z trzech cykli odpowiada osobny wiersz w definicji
`pattern` w sprawdzianie.

* **Trójkąt** ma wierzchołki $0,1,2$. Przez zmianę nazw przyjmujemy
  $x_0\ge x_1\ge x_2$. Daje to przypadek `triangle`.
* **Ścieżka $0,1,2,3$** wykorzystuje wszystkie trzy cykle w tej kolejności.
  Końce ścieżki mają barwę wszystkich krawędzi $H$, więc blokują je
  pozycje $y$. Cykl pierwszy może blokować tylko 3, ostatni tylko 0,
  środkowy co najwyżej jeden koniec. Jeśli blokują oba skrajne cykle,
  odwracamy w razie potrzeby ścieżkę, by $x_1\ge x_2$ (`three`).
  W pozostałych przypadkach po ewentualnym odwróceniu pierwszy blokuje 3,
  a środkowy 0. Rozpatrujemy obie kolejności $x_1,x_2$
  (`threea`, `threeb`).
* **Krawędź $01$** ma oba końce zablokowane. Jeśli blokuje je jeden
  cykl, zajmują w nim obie pozycje $j,j'$. Końce krawędzi jednobarwnej
  trzeciego cyklu mają barwę przeciwną do 0 (`jj1`) lub taką samą (`jj2`).
  Jeśli blokują je dwa różne cykle, mamy trzy możliwości
  `jj0`, `jy0`, `yy0` po zamianie końców w razie potrzeby.
  Pozycję typu $j$ ustawiamy zawsze jako drugą w zapisie cyklu.

W ostatniej grupie dopisujemy po jednej cyfrze dla cykli drugiego
i trzeciego. Cyfra 0 oznacza $x_c\ge x_d$, a 1 nierówność odwrotną.
Przy blokadzie w $y$ albo w swobodnym cyklu można odwrócić zapis i wybrać
0. W `jj1` i `jj2` odwrócenie drugiego cyklu wymaga jeszcze zamiany 0 i 1
na pierwszej krawędzi, co jest dozwolone. W `jj0` możemy zamienić
cykle drugi i trzeci wraz z nazwami końców, więc wystarczą 00, 01, 11.
W `jj0_00`, `jj0_11` i `yy0_00` ta symetria pozwala założyć
$x_0\ge x_1$. Łącznie mamy $1+3+2+3+2+1=12$ przypadków.

## 2. Nierówności użyte w certyfikacie

Z [019, §1](../019-piec/README.md) każdy obwód jest najwyżej
$4+1/8-(1-D)$. Średni obwód przekracza $4+1/30$, zatem
$1-D<11/120$, $0\le k<11/109<101/1000$. Z [005, (6)](../005-nieparzyste/README.md)
mamy $h_i\le\sqrt{1-D}/(1-\sqrt{1-D})<0.436$, stąd
$\ell_i=(x_i+h_i)/2\le0.718$.

Każdy wiersz ma postać $f\le0$. Wiersz `m` dla mas $a_i\ge0$ to
$$
4\sum_{i<j}a_i a_j p_{ij}-(1+k)\left(\sum_i a_i\right)^2\le0.
$$
Pozostałe wiersze mają następujące znaczenie.

| Kod | Nierówność |
|---|---|
| `d,n,t` | $p_{ij}\le1$, $-p_{ij}\le0$, $p_{ij}\le p_{ir}+p_{rj}$ |
| `c,r,s` | $x_i\le1$, wybrany porządek $x_j\le x_i$, symetria $x_1\le x_0$ z §1 |
| `w` | $2\sum_{ij\in E(C)}p_{ij}\le 2+\sum_{\{i,j\}\subset V(C)}p_{ij}$ z [004, §1](../004-rownosc/README.md), $\Phi\ge0$ |
| `b` | $x_i\le A$ lub $x_i\ge A$ na bieżącej gałęzi |

Dla różnych barw Ptolemeusz na $i,j,P,Q$ daje
$$
p_{ij}\le(1-t_i)(1-t_j)+\ell_i\ell_j
=1-t_i+\ell_i h_j-(1-x_i)t_j.
$$
Wiersze `o,p` ograniczają dwa ostatnie składniki przez $0.718h_j$
lub $0.436\ell_i$. Przy $x_i\le A$ wiersz `a` ogranicza je przez
$\min(A,(A+0.436)/2)h_j-(1-A)t_j$.
Dla jednakowych barw Ptolemeusz daje
$$
p_{ij}\le\ell_i+\ell_j-x_i t_j-t_i h_j.
$$
Przy $x_i\ge A$ wiersz `l` zastępuje $x_i$ przez $A$ oraz $t_i$
przez $\max(0,(A-0.436)/2)$.

## 3. Jak odczytać dowód

Każdy przypadek ma drzewo. Węzeł $[i,z,L,R]$ dzieli zakres przy
$A=z/10\,000$. Lewa gałąź wymaga $x_i\le A$, prawa $x_i\ge A$.
Liść zawiera wiersze z nieujemnymi mnożnikami całkowitymi. Sprawdzian
zaczyna od
$$
10^{14}\left(\sum_C\sum_{ij\in E(C)}p_{ij}-\frac{121}{10}(1+k)\right).
$$
Od tej formy odejmuje wskazane wielokrotności $f$ dla testów mas
i $20\,000f$ dla pozostałych wierszy. Forma może tylko wzrosnąć.
W 96 liściach jej reszta jest niedodatnia już po ograniczeniu każdego
$p_{ij}$ do $[0,1]$ i $k$ do $[0,101/1000]$.

W pozostałych 12 liściach wybieramy odwzorowanie $\pi$ na $P,Q,S$.
Punktem S jest pierwszy wierzchołek w porządku trójkąta, wcześniejszy
z $1,2$ na długiej ścieżce albo wcześniejszy koniec krawędzi
jednobarwnej drugiego cyklu przy ścieżce długości jeden.
W tym ostatnim przypadku także wcześniejszy koniec z trzeciego cyklu
odwzorowujemy na S. Inne punkty odwzorowujemy na ich bliższy koniec
średnicy. Dla $a_i=p_{i,\pi(i)}$ zachodzi
$$
v p_{ij}\le v p_{\pi(i),\pi(j)}+|v|(a_i+a_j).
$$
Bezpośrednie składniki $v a_i$ zachowujemy ze znakiem.
Sprawdzian potwierdza, że współczynnik każdego $a_i$ jest niedodatni,
a reszta jest równa
$$
\alpha\left(p_{SP}+p_{SQ}-\frac{21+121k}{20}\right),\qquad \alpha\ge0.
$$
To nie więcej niż zero z testu mas $5,5,1$ na $P,Q,S$.
Zatem we wszystkich 108 liściach początkowa forma jest niedodatnia,
co przeczy założeniu.

## 4. Powstanie certyfikatu

Mnożniki znaleźliśmy przez programowanie liniowe w HiGHS. Zaczynaliśmy
od trójkątów, ograniczeń średnicy, porządków i wierszy dla cykli.
Na tabeli odległości zwróconej przez solver szukaliśmy naruszonych
testów mas, przesuwając masę między parami punktów. W pobliżu równości
zachowywaliśmy także łączne masy $5,5,1$ na klasach odwzorowania $\pi$.
Gdy to nie wystarczało, dzieliliśmy zakres $x_i$ przy krawędzi z dużą
różnicą między granicą liniową a nierównością Ptolemeusza.
Mnożniki dualne po przeskalowaniu i zaokrągleniu zapisaliśmy wraz
z masami i podziałami. Do odtworzenia dowodu wystarcza sprawdzenie
tych liczb. Żaden wynik zmiennoprzecinkowy nie wchodzi do sprawdzianu.
