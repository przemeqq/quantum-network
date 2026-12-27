# 070 · Dwie ceny dla ułamkowego pakowania pięciokątów

**Twierdzenie.** Przyjmijmy [definicje pakowania z 046](../046-pakowanie/README.md).
Dla dowolnego pakowania niezgodnych podrodzin pięciokątów o łącznej
wadze $\nu>0$ i $\tau=t/\nu\le59/19$ zachodzi
$$
\boxed{\displaystyle
\kappa_{\rm P}\le4t+\nu F(\tau),\qquad F(x)=\frac{(x-1)^2}{4(3x+1)}.}
$$
Do $\tau=3$ wystarcza [057, §3](../057-piec-listy/README.md).
Nowy zakres to $3<\tau\le 3+2/19$. Nie ograniczamy rozmiaru żadnej
podrodziny. Przedział $59/19<\tau<9$ objął późniejszy
[dowód 083](../083-wszystkie-pakowania/README.md).

## 1. Kiedy można pominąć cel lokalny

Niech $Y_C$ będzie obwodem w ustalonej dopuszczalnej tabeli,
$u=\max_C(Y_C-4)$ i niech $B$ będzie niezgodną podrodziną rozmiaru $m$.
Gdyby H47 była prawdziwa dla wszystkich grafów, to dla każdego
rzeczywistego $x\ge m$ koniecznie
$$
\sum_{C\in B}(Y_C-4)+(x-m)u\le F(x). \tag{1}
$$
Istotnie, bierzemy $r$ rozłącznych kopii $B$ z wagą 1 każda
i $\lfloor r(x-m)\rfloor$ osobnych kopii cyklu realizującego $u$.
Odległości przenosimy z początkowej tabeli. Dopuszczalność zachowujemy
jak w [057, §1](../057-piec-listy/README.md). Dzielimy przez $r$
i przechodzimy do granicy. Jeśli H47 formułujemy dla maksymalnego
pakowania, wystarczy monotoniczność prawej strony w wadze pakowania.

Dla $m>x$ ta argumentacja nie działa. Dokładne kryterium dla całej H47
jest następujące. Dla każdej ustalonej tabeli z rozkładem i każdego $x\ge2$
musi istnieć jedna liczba $\lambda\ge u$ taka, że dla wszystkich
niezgodnych podrodzin $B$ zachodzi
$$
Z(B):=\sum_{C\in B}(Y_C-4)\le F(x)+(|B|-x)\lambda .
$$
To także wystarcza. Przy $x=t/\nu$ mnożymy te nierówności przez wagi
pakowania, a niewykorzystaną część pojemności każdego cyklu liczymy
po $\lambda$. Składniki z $\lambda$ się znoszą.

Aby wykazać konieczność, dla $|B|=x$ stosujemy (1). Dla $m=|B|<x$
otrzymujemy z (1) górną granicę na $\lambda$ równą
$(F(x)-Z(B))/(x-m)\ge u$. Dla $n=|B'|>x$ potrzebujemy dolnej granicy
$(Z(B')-F(x))/(n-x)$. Każda dolna granica jest co najwyżej równa
każdej górnej. Istotnie, jak powyżej bierzemy oddzielne kopie $B,B'$
w proporcji dążącej do $(n-x):(x-m)$. H47 daje po przejściu do granicy
$$
(n-x)Z(B)+(x-m)Z(B')\le(n-m)F(x).
$$
Jest tylko skończenie wiele podrodzin, więc można wybrać największą
z dolnych granic i $u$. W kryterium wolno zatem zwiększyć $\lambda$
ponad $u$. Poniżej pokryjemy w ten sposób dodatkowy koszt większych
podrodzin z zapasu na trójkach i parach.

## 2. Średnica i cel dla pojedynczej podrodziny

Załóżmy przekroczenie granicy twierdzenia przy $3\le\tau\le59/19$.
Wybieramy końce średnicy $D=d(P,Q)>0$. Jak w
[019](../019-piec/README.md) piszemy
$$
p=d/D,\quad q=1-D,\quad k=q/D,\quad e_C=Y_C/D-4,\quad
L=3+\frac4{\tau-1},\quad M_z=(z+1)k+\frac{1+k}{4z},\quad M=M_L.
$$
Mamy $A=4.9\le L\le5$, $5.95k+0.05\le M<1$.
Istotnie z [004, (1)](../004-rownosc/README.md) dostajemy $e_C\le M_z$
dla $z\ge2$. Przy $z=2$ każdy obwód jest najwyżej $4+1/8-q$.
Średnia przekracza $4+1/[L(L+1)]\ge4+1/30$, więc
$q<11/120$, $k<11/109<0.101$. To daje też podaną górną granicę na $M$.
Oznaczmy $\delta=M-\max_C e_C\ge0$.

Dla podrodziny $B$ rozmiaru $m$ połóżmy
$$
R(B)=\sum_{C\in B}e_C-(m-1)M .
$$
Przy $k\ge0.018$ przyjmujemy $\xi=0$. Przy $k\le0.018$ możemy użyć
$\xi=\min(\delta,M/12)$. Wykażemy dla każdej niezgodnej podrodziny
$$
\boxed{R(B)\le\left(\frac{19}4(m-3)-\frac12\right)\xi.} \tag{2}
$$
Równoważnie suma nieujemnych cen
$M-e_C+19\xi/4$ w każdej niezgodnej podrodzinie wynosi co najmniej
$M+59\xi/4$. Po zsumowaniu z wagami pakowania otrzymujemy
$$
\sum_C e_C\le(t-\nu)M+\frac{19t-59\nu}{4}\xi\le(t-\nu)M .
$$
Ponieważ $D(4t+(t-\nu)M)=4t+\nu F(\tau)$, to wystarczy do sprzeczności.

## 3. Pary i większe podrodziny

Przy $m=2$ z [048](../048-wiele-piec/README.md) mamy
$R(B)\le4k-M\le0$. W zakresie $k\le0.018$ zachodzi $M\ge8k$,
więc $R(B)\le-M/2\le-21\xi/4$. To daje (2) w obu zakresach.
Przy $m\ge4$ z [045](../045-wzor/README.md) wiemy, że
$$
R(B)\le(m-1)(M_{L_m}-M),\qquad L_m=3+4/(m-1).
$$
Jeśli $k\ge0.018$, to $L_m<L$ i
$$
M_{L_m}-M=(L-L_m)\left(\frac{1+k}{4LL_m}-k\right)\le0,
$$
bo $(12A-1)0.018>1$. W tym zakresie zostają tylko trójki.

Przy $k\le0.018$ udowodnimy niżej trzy nierówności
$$
R(B)\le
\begin{cases}
-\xi/2 & m=3,\\
17\xi/4 & m=4,\\
(12-m)\xi & m\ge5 .
\end{cases} \tag{3}
$$
Pierwsze dwa wiersze to (2). W ostatnim wystarczy
$12-m\le(19m-59)/4$ przy $m\ge5$.

## 4. Barwy i trójki

Barwę wyznacza bliższy koniec średnicy, przy remisach zawsze $P$.
Stosujemy $\ell_i,t_i,h_i=\ell_i-t_i,x_i=\ell_i+t_i$
z [027](../027-trzy-pieciokaty/README.md). Górne granice $H$ na $h_i$
wynoszą odpowiednio $0.16$ przy $k\le0.018$ i $0.436$ przy $k\le0.101$.
Wynika to z $h_i\le\sqrt q/(1-\sqrt q)$.

Przy $k\le0.018$ każdy cykl z $e_C>0$ ma jedną krawędź jednobarwną.
Istotnie z [019, (1)](../019-piec/README.md) dostajemy
$$
D\left[\sum_{i\in C}h_i-\frac89(e_C+1/2)\right]
\le\frac{94}9 q-\frac{23}{72}-\frac{17}9 e_CD<0 .
$$
Wystarcza teraz §4 w 019, bo $e_C\le M_2<1/2$.
Przy naruszeniu pierwszej nierówności (3) każdy cykl trójki ma
$e_C>2\delta-\xi/2\ge0$.

Przy $k\ge0.018$ i $R(B)>0$ dla trójki każdy jej cykl spełnia
$e_C>2(M-M_2)$. Zatem
$$
e_CD>2\left((A-2)q+\frac1{4A}-\frac18\right).
$$
Tutaj użyliśmy $M_L\ge M_A$ dla $L\ge A$, gdyż
$q\ge0.018/1.018>1/(4A^2)$. Po podstawieniu do poprzedniego
oszacowania otrzymujemy funkcję afiniczną z ujemną stałą i ujemnym
współczynnikiem przy $q$. Znowu działa §4 w 019.

Stosujemy dokładnie 12 przypadków z 027, §1. Dla każdej takiej
konfiguracji trzech cykli [sprawdzian](sprawdz.py) potwierdza
$$
\sum_{i=0}^2e_{C_i}\le
\begin{cases}
2M-\xi/2 & k\le0.018,\\
2M & k\ge0.018 .
\end{cases} \tag{4}
$$
Nie wymaga niezgodności poza wskazanymi pozycjami i porządkami.
To wyklucza oba założone naruszenia.

## 5. Pięć konfiguracji dla $m\ge5$

Pozostaje $k\le0.018$. Jeśli $\delta\ge M/12$, to
$R(B)\le M-m\delta\le(12-m)\xi$. Dalej $\xi=\delta<M/12$.
Przy naruszeniu trzeciej nierówności (3) każde $r$ różnych cykli
z $B$ spełnia
$$
\sum_{i=1}^r e_{C_i}>(r-1)M+(12-r)\delta . \tag{5}
$$
W szczególności $e_C>11\delta$ na każdym cyklu $B$ i na najlepszym
cyklu całej rodziny. Mają one po jednej krawędzi jednobarwnej.

Stosujemy [wybór zachłanny z 057, §2](../057-piec-listy/README.md)
na $B$. Z niezgodności dostajemy niepokrytą krawędź $12$ na cyklu
$C_1$ oraz świadków niewybrania jej końców. Jeżeli oba końce są
zablokowane na pozycjach wewnętrznych, używamy ostatnich ośmiu
przypadków z (4). Przy jednym wspólnym świadku na pozycjach $j,j'$
dołączamy dowolny trzeci cykl z $B$. Daje to sprzeczność z (5).

W pozostałych przypadkach przyjmujemy, że 1 ma wcześniej wybranego
sąsiada 0 na $C_0$, więc $h_1\le h_0$. Jak w 057 zostają

* DD z drugim wcześniejszym sąsiadem 3 na $C_2$, przy $h_2\le h_1$
  po zamianie stron i $h_2\le h_3$,
* DJ z blokadą 2 na $j$ cyklu $C_2$ i dwoma porządkami końców
  jego krawędzi jednobarwnej,
* DY z blokadą na $y$ cyklu $C_2$ i jednym porządkiem przez odwrócenie,
* DY1 z blokadą na $y$ cyklu $C_0$.

W każdym przypadku sprawdzian potwierdza zaprzeczenie (5)
przy $r=3$ lub $r=2$ dla DY1. Dodatkowe zbieżności punktów są dozwolone,
bo masy w jednym punkcie można sumować.

## 6. Cztery pięciokąty

Załóżmy $k\le0.018$, $m=4$ i $R(B)>17\xi/4$. Wtedy na każdym
z czterech cykli mamy $e_C>3\delta+17\xi/4\ge0$, więc działa §4.
Jak w [034](../034-sciezka-trzy/README.md), niezgodność oznacza
trójkąt krawędzi jednobarwnych albo prostą ścieżkę długości 1 lub 3
między zablokowanymi końcami. Jeśli układ wraz z wybranymi blokadami
mieści się na trzech cyklach, używamy (4), w razie potrzeby dobierając
trzeci cykl z $B$. Pozostały cykl wnosi najwyżej $M$. Otrzymujemy
$R(B)\le-\xi/2$, sprzeczność.

Zostaje ścieżka długości 3 z co najmniej jedną blokadą zewnętrzną.
Stosujemy [034, §1](../034-sciezka-trzy/README.md), dokładnie 14
przypadków z wierszy joint, middle i far. W każdym sprawdzian
potwierdza $\sum_{C\in B}e_C\le3M+17\xi/4$. To kończy dowód (3).

## 7. Nierówności liniowe dla całego przedziału

Traktujemy $k,M$ jako osobne zmienne i używamy $M\ge5.95k+0.05$.
Zmienna DELTA oznacza $\xi$ w (4) i §6 oraz $\delta=\xi$ w (5).
Kod $\mathrm{dd}$ stosuje $e_C+\xi\le M$, a $\mathrm{cap}$ oznacza
$12\xi\le M$. Porządki wysokości w §5 mają kod $\mathrm{hh}$.

**Test trzech grup** ma kod $\mathrm{mp}$. Dzielimy punkty na grupy
$P',Q',S'$ według projekcji z [031, §3](../031-blokady/README.md).
Grupę $S'$ tworzą wyróżnione punkty. Pozostałe dzielimy według barwy.
W (4) wybór wyróżnionych punktów pochodzi z 027, w §6 z 034. W §5 są to
0 oraz, jeśli występuje $C_2$, punkt 3 w DD albo większy według
porządku $x$ koniec krawędzi jednobarwnej $C_2$.

W każdej grupie wybieramy nieujemne wagi o sumie 1. Przez $W_{ij}$
oznaczmy sumę iloczynów wag przez odległość $p$ po parach z grup
$i,j$, przy $i=j$ każdą parę liczymy jednokrotnie. Dajemy masy
$L,L,1$ na grupach w podanych proporcjach. Po podzieleniu testu
mas przez $L$ dostajemy
$$
L(W_{PP}+W_{QQ})+L(W_{PQ}-1)+W_{PS}+W_{QS}+W_{SS}/L\le1+M.
$$
W pierwszym składniku zmniejszamy $L$ do $A$, w drugim zwiększamy
do 5, bo $W_{PQ}\le1$. W ostatnim zastępujemy $1/L$ przez $1/5$.
Wynik jest liniowy i zachowuje równość, gdy każda grupa zajmuje
jedną pozycję, dwie pierwsze w końcach średnicy i trzecia na wysokości $M$.

**Przeniesienie z najlepszego cyklu** ma kod $\mathrm{tr}$ i dotyczy
tylko §5. Dla $a=0.1,0.2,\ldots,1.1$ stosujemy
$$
\delta\ge a\left(h_i-\frac{1+a}{A}\ell_i\right).
$$
To [030, §4](../030-male-t/README.md) z $Z=L$ po zmniejszeniu
mianownika do $A$. Mamy $a\le2(A-2)/5$. Do użycia §§2–4 z 030
wystarczają tamte stałe z §1. Tutaj $H=0.16$, $\ell_i\le0.58$,
$M\le6.05\cdot0.018+0.05<0.16$, a na najlepszym cyklu
$g\le L\delta/(L-2)<0.023$ z 004. W oszacowaniu $M$ zwiększamy
najpierw $k$ do $0.018$. Przy tym $k$ funkcja $z\mapsto M_z$
rośnie dla $z\ge A$, więc można zwiększyć $L$ do 5. Daje to wszystkie
potrzebne granice z 030, w tym $V<0.84$ i $\min(X,Y)<0.608$.

**Pozostałe wiersze** pochodzą z [031, §2](../031-blokady/README.md)
i [037](../037-oplaty/README.md). Przy $\mathrm{o3,p3,a3,l3,rv1,rv2}$
korzystamy z bieżącego $H$ i $U=(1+H)/2$. Wiersz $\mathrm{g}$ jest
testem z 004 dla podanego parametru $z\ge2$. Kod $\mathrm{dn}$
oznacza nieujemność $\xi$. Weryfikator wylicza
formy z pozycji na cyklach i z granic gałęzi.

## 8. Kontrola certyfikatów

[Dane](wagi.json.gz) obejmują 12 drzew dla każdego wiersza (4)
i 5 dla §5. [Dodatkowe dane](cztery.json.gz) obejmują 14 drzew dla §6.
Węzły dzielą zakres $x_i$ przy wartości $z/10000$.
W liściu od celu pomnożonego przez $10^{17}$ odejmujemy kombinację
nierówności o nieujemnych wagach całkowitych. Obliczenia wykonujemy
na liczbach wymiernych. Dla 426 liści wystarczają przedziały,
w tym $0\le M\le1$, $0\le\mathrm{DELTA}\le2$. Dla 11 dodajemy do reszty
nieujemny składnik z 031, §3 w skali $10^{17}/10000$.
Pozostałe 31 liści stosuje projekcję z 031. Po rozliczeniu błędów
przez trójkąty zostaje nieujemna wielokrotność $h_S-M\le0$.

Wagi znaleziono programowaniem liniowym w HiGHS. Do sprawdzenia
wystarcza biblioteka standardowa Pythona. Z katalogu głównego uruchom

    python -B -X utf8 paper/v4.0/data/070-piec-ulamki/sprawdz.py
