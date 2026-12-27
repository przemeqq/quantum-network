# 031 · Dwa końce zablokowane wewnątrz innych pięciokątów

**Twierdzenie.** Niech $4\le t\le26$. Graf prosty ma ustalony rozkład na
$t$ rozłącznych krawędziowo pięciokątów. Jeśli dla dopuszczalnej
pseudometryki suma obwodów przekracza
$$
T=4t+\frac{(t-1)^2}{4(3t+1)},
$$
to po przypisaniu barw według bliższego końca dowolnej średnicy żadna
krawędź jednobarwna nie ma obu końców zablokowanych. Punkt jest
zablokowany, gdy w pewnym pięciokącie leży poza końcami jedynej
krawędzi jednobarwnej tego pięciokąta. Przy remisach wybieramy zawsze
ten sam koniec średnicy.

Twierdzenie dotyczy ścieżki długości 1 w [redukcji z 014](../014-obrecz/README.md).
Pozostają inne przeszkody, np. wybór S na wcześniejszym sąsiedzie
w [algorytmie z 023](../023-koszty/README.md).

## 1. Trzy cykle i wspólna strata

Przyjmijmy przekroczenie $T$. Z [019](../019-piec/README.md) każdy
pięciokąt ma jedną krawędź jednobarwną. Używamy skali
$p=d/D$ dla średnicy $D=d(P,Q)>0$. Jak w [027](../027-trzy-pieciokaty/README.md)
piszemy $k=1/D-1$, $\ell_i,t_i,h_i$ oraz $x_i=\ell_i+t_i$.
Niech
$$
L=3+4/(t-1),\qquad M_Z=(Z+1+1/(4Z))k+1/(4Z),\qquad M=M_L,
\qquad e_C=\sum_{ij\in E(C)}p_{ij}-4.
$$
Z [004, (1)](../004-rownosc/README.md) mamy $e_C\le M_Z$ dla $Z\ge2$.
Połóżmy $\delta=M-\max_C e_C$. Z tożsamości $T/D=4t+(t-1)M$
wynika $\sum_C e_C>(t-1)M$, zatem $0\le\delta<M/t$.

Gdyby oba końce $0,1$ krawędzi jednobarwnej w $C_0$ miały blokady,
wybieramy cykle $C_1,C_2$ świadczące o tych blokadach. Jeśli obie
blokady pochodzą z jednego cyklu, wybieramy jako $C_2$ dowolny trzeci
cykl. Ograniczając pozostałe $t-3$ składników przez $M-\delta$,
otrzymujemy
$$
\boxed{\ e_{C_0}+e_{C_1}+e_{C_2}-2M-(t-3)\delta>0.\ } \tag{1}
$$
Certyfikaty wykazują niedodatniość lewej strony.

Wystarczy osiem przypadków z ostatniej grupy w [027, §1](../027-trzy-pieciokaty/README.md).
Zapisujemy cykl jako $(c,j,y,j',d)$ z krawędzią jednobarwną $cd$.
W przypadku blokad na różnych cyklach oznaczenia `j` i `y` podają
ich pozycje. W przypadku wspólnego cyklu obie blokady leżą na $j,j'$.
Krawędź jednobarwna swobodnego cyklu ma wtedy barwę przeciwną do 0
(`jj1`) albo tę samą (`jj2`). Po znaku podkreślenia cyfry podają
porządek końców $c,d$ w $C_1,C_2$. Cyfra 0 oznacza $x_c\ge x_d$,
cyfra 1 odwrotnie. Dopuszczalne zmiany nazw są takie jak w 027.
Inne współdzielone punkty zapisujemy jako oddzielne wystąpienia.
Ich odległość może być zerowa, a masy w jednym punkcie sumujemy.

| Przypadek | Liczba liści dla $4\le t\le26$ |
|---|---:|
| `jj0_00` | 415 |
| `jj0_01` | 294 |
| `jj0_11` | 269 |
| `jy0_00` | 267 |
| `jy0_10` | 246 |
| `yy0_00` | 240 |
| `jj1_00` | 258 |
| `jj2_00` | 252 |

## 2. Użyte nierówności

Przyjmijmy $H=0.401$ dla $4\le t\le11$ z [030, §1](../030-male-t/README.md)
oraz $H=0.313$ dla $t\ge12$ z [024, §1](../024-polowa/README.md).
Stąd $h_i\le H$, $\ell_i\le(1+H)/2$. Nadal mamy $k\le0.101$ jak
w 027 i $\delta<2$, bo $M<0.539$.

Kody `m,t,d,n,c,r,s,w,b,a,l` oznaczają te same nierówności co
w [027, §2](../027-trzy-pieciokaty/README.md). Dla `a,l` pozostawiamy
słabszą stałą $0.436$. W `o,p` korzystamy z dokładniejszych granic
$(1+H)h_j/2$ i $H\ell_i$ na $p_{ij}-1+t_i$ dla różnych barw.

**Drugi kierunek Ptolemeusza.** Dla punktu $j$ oznaczmy bliższy
i dalszy koniec średnicy przez $P_j,Q_j$. Mamy
$$
p_{iP_j}-p_{ij}\le p_{iP_j}t_j+p_{iQ_j}\ell_j.
$$
To Ptolemeusz dla iloczynu $p_{iP_j}p_{jQ_j}$.
Wiersz `rev` stosujemy przy $x_i\ge A$. Po prawej stronie bliższą
odległość od $i$ ograniczamy przez $0.701$, a dalszą przez
$\min(1,1-(A-0.401)/2)$, bo $t_i=(x_i-h_i)/2$.

**Testy ze stratą.** Dla $Z>2$ i $0<r\le b(Z-2)$ stosujemy
$$
\delta\ge M-M_Z+r\left(h_i-\frac{1+r}{Z}\ell_i\right). \tag{2}
$$
Przy $4\le t\le11$ bierzemy $b=2/5$ z [030, §4](../030-male-t/README.md).
Przy $t\ge12$ mamy $b=1/2$. Istotnie, w [024](../024-polowa/README.md)
zachowujemy cykl o największym obwodzie i wszystkie stałe z §1.
W §§2–3 bierzemy $a=(Z-2)/r\ge2$. Przy
$h_i>(1+r)\ell_i/Z$ nadal mamy $h_i>\ell_i/a$, więc obowiązuje
oszacowanie (5) z 024. W §4 zmieniamy parametr mas na $Z$.
Zapas przed przeniesieniem jest najwyżej
$Z(\delta+M_Z-M)-(Z-2)g$. Wzrost energii jest co najmniej
$r(Zh_i-(1+r)\ell_i)-(Z-2)g$. To daje (2). Przy
$h_i\le(1+r)\ell_i/Z$ wystarcza $\delta\ge M-M_Z$.

Pozostałe wiersze mają następujące znaczenie. Piszemy
$J_C=\sum_{i\in C}h_i$.

| Kod | Nierówność |
|---|---|
| `delta` | (2) przy $Z=L$. Dodatnia liczba $y$ koduje $r=y/20$, zero oznacza $r=b(L-2)$. |
| `sup` | (2) przy $Z=y/20$ oraz $r=b(Z-2)$. |
| `gamma` | $\delta\ge M-M_Z$ przy $Z=y/20\ge2$. |
| `dd` | $e_C+\delta\le M$. |
| `g` | $2e_C+(Z-2)J_C\le(Z+1/2)^2 k+1/4$ dla $Z=y/2\ge2$ z [004, (1)](../004-rownosc/README.md). |
| `e` | $e_C\le J_C$ z [004, §1](../004-rownosc/README.md). |
| `H,q,k,dn,du` | $h_i\le H$, $k\ge0$, $k\le0.101$, $\delta\ge0$, $\delta\le2$. |

## 3. Sprawdzanie certyfikatów

[Dane](certyfikat.json.gz) to JSON skompresowany programem gzip.
Każda para przypadku i liczby cykli ma osobne drzewo w formacie z 027.
Sprawdzian mnoży lewą stronę (1) przez $10^{17}$. W każdym liściu
odejmuje od niej podane nieujemne całkowite wielokrotności wierszy
zapisanych jako $f\le0$. Wspólny czynnik $20\,000$ w kodzie usuwa
część mianowników. Forma może tylko wzrosnąć.

Oznaczmy przez $S,S'$ wcześniejsze końce w $C_1,C_2$. W 2057 liściach
wystarczają przedziały $0\le p_{ij}\le1$, $0\le k\le0.101$ i
$0\le\delta\le2$. W razie potrzeby przed tym sprawdzeniem dodajemy
do formy $10^{17}F/5000$, gdzie
$$
F=M-h_S+\delta+p_{SS'}+\sum_{i\notin\{S,S'\}}\ell_i\ge0.
$$
Nierówność $h_S\le M$ wynika z testu mas $L,L,1$ na $P,Q,S$.

W 184 liściach stosujemy odwzorowanie z [027, §3](../027-trzy-pieciokaty/README.md).
Punkty $S,S'$ odwzorowujemy na $S$, inne na ich bliższe końce średnicy.
Przy różnych barwach $S,S'$ trójkąt daje
$|p_{SP}-p_{SQ}|\le2p_{SS'}$. Możemy więc zastąpić współczynniki
$\alpha,\beta$ przy $p_{SP},p_{SQ}$ ich średnią, dodając
$|\alpha-\beta|p_{SS'}$ do błędu. Sprawdzian potwierdza niedodatniość
współczynników błędu i $\delta$. Pozostaje nieujemna wielokrotność
$h_S-M\le0$. Tak otrzymujemy sprzeczność z (1).

Mnożniki znaleźliśmy w HiGHS metodą z [027, §4](../027-trzy-pieciokaty/README.md).
Do początkowych testów dodaliśmy masy jednostkowe na cyklu i po
$L-2$ na końcach średnicy z przeniesieniem $1/4,1/2,1$ albo $L-2$
do punktu odpowiedniej barwy. W funkcji celu uwzględniliśmy $F/5000$,
aby po zaokrągleniu mnożników móc ograniczyć resztę przez przedziały.
O poprawności decyduje dokładne sprawdzenie danych.

Z katalogu głównego uruchom

    python -B -X utf8 paper/v4.0/data/031-blokady/sprawdz.py

[Sprawdzian](sprawdz.py) wymaga tylko biblioteki standardowej Pythona
od wersji 3.10. Sprawdza 184 drzewa i 2241 liści na liczbach
całkowitych oraz ułamkach.
