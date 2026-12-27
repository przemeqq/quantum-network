# 046 · Ostra stała pakowania i rola wyboru rozkładu

Niech $\mathcal C$ będzie rozkładem grafu prostego $G$ na $t$ cykli $C_n$
przy $n\ge4$.
Stosujemy [definicje i twierdzenie 045](../045-wzor/README.md).
Niech $\mathcal I$ składa się z tych podrodzin $\mathcal C$,
które nie są zgodne. Dla parzystego $n$ oznacza to, że ich suma
nie jest dwudzielna. Przez $\nu(\mathcal C)$ oznaczamy maksimum
$\sum_{I\in\mathcal I}a_I$ przy
$$
a_I\ge0,\qquad \sum_{I\ni C}a_I\le1\quad(C\in\mathcal C).
$$
Ograniczenia dotyczą cykli rozkładu, więc wspólne wierzchołki nie zużywają
dodatkowej pojemności. Dla zgodnego rozkładu $\nu=0$. Gdy $\mathcal C$
jest niezgodny, mamy $1\le\nu\le t/2$.

## 1. Wszystkie długości

Oznaczmy przez $g_n(m)$ dokładną najmniejszą dodatnią stratę przy
$m$ cyklach z [045](../045-wzor/README.md). Dla każdego pakowania zachodzi
$$
\boxed{\displaystyle
tU_n-\kappa_{\rm P}(G)\ \ge\ \sum_I a_I g_n(|I|)
\ \ge\ c_n\sum_I a_I,}\qquad
c_n=\begin{cases}
2-1/(2n-4)&n\text{ parzyste},\\
3/20&n=5,\\
1/[2(n-2)]-1/[4(2n-3)]&n\ge7\text{ nieparzyste}.
\end{cases} \tag{1}
$$
Zatem lewa strona wynosi co najmniej $c_n\nu(\mathcal C)$.
W szczególności dla kwadratów współczynnik to $7/4$.

**Dowód.** Dla dowolnej dopuszczalnej tabeli połóżmy
$d_C=U_n-\sum_{e\in E(C)}d(e)\ge0$. Na podrodzinie $I$ suma $d_C$
wynosi co najmniej $g_n(|I|)$, bo ograniczenie tabeli pozostaje
dopuszczalne. Mnożymy przez $a_I$ i sumujemy. Przy każdym $d_C$
współczynnik wynosi co najwyżej 1. Przechodzimy do minimum całkowitej
straty i stosujemy wartość $c_n=\min_{m\ge2}g_n(m)$ z 045.

**Ostrość dla dowolnej liczby przeszkód.** Dla każdego $m\ge2$ i $r\ge1$
weźmy $r$ kopii tego samego spójnego przykładu osiągającego $g_n(m)$
z 045. Sklejamy je w jednym wybranym wierzchołku, zawsze tym samym
w każdej kopii. Nadal mamy graf prosty. Każda kopia wchodzi do
pakowania z wagą 1. Odwzorowując wszystkie kopie na tę samą
optymalną tabelę, uzyskujemy stratę $r g_n(m)$. Dla $m$ minimalizującego
$g_n$ oznacza to równość w obu częściach (1) oraz $\nu=r$.
W szczególności poprawa współczynnika nie jest możliwa nawet przy
warunku spójności i dowolnie dużej liczbie cykli.

**Różne rozkłady.** Można dopuścić bloki z innych rozkładów i nawet
ważone grafy. Dla $w_e\ge0$ przyjmujemy
$\kappa_{\rm P}(G,w)=\max_d\sum_e w_e d(e)$ po dopuszczalnych tabelach.
W każdym bloku $I$ cykle są rozłączne krawędziowo,
między blokami mogą się nakładać. Dopuszczamy bloki jednocykliczne
jako wypełnienie, z kosztem zero. Wymagamy, by $\sum_{I:e\in E(I)}a_I=w_e$
na każdej krawędzi. Wtedy w (1) bierzemy $t=\sum_e w_e/n$, a obie sumy
po prawej dotyczą tylko bloków niezgodnych. Wystarczy zsumować obwody
po blokach z ich wagami. Dla parzystego $n$ można osłabić warunek
do $\sum_{I:e\in E(I)}a_I\le w_e$, bo $U_n=n$ i każda pozostała jednostka
wagi krawędzi daje co najwyżej jeden. Dla nieparzystego $n$ przy
niepokrytej wadze $R$ odejmujemy od dolnej granicy
$(1-U_n/n)R$. W tych sformułowaniach liczymy bloki **krawędziami**
i dopuszczamy sumowanie wag cykli z różnych rozkładów tego samego grafu.

## 2. Jak bardzo wybór rozkładu może zmienić wynik?

**Twierdzenie.** Dla parzystego $n\ge4$ i dwóch rozkładów
$\mathcal C,\mathcal D$ zbioru krawędzi tego samego grafu na cykle $C_n$
mamy
$$
\boxed{\displaystyle \nu(\mathcal C)\le \frac n2\,\nu(\mathcal D).} \tag{2}
$$
Stała $n/2$ jest najlepsza możliwa dla każdego parzystego $n$.
Osiągamy ją na grafie spójnym, na którym (1) dla $\mathcal C$ wyznacza
dokładną wartość $\kappa_{\rm P}$.

**Dowód górnej granicy.** Niech $\omega(G)$ oznacza największą łączną
wagę ułamkowego pakowania prostych cykli nieparzystych, z ograniczeniem
1 na każdej krawędzi. Pokażemy
$$
2\nu(\mathcal C)\le\omega(G)\le n\nu(\mathcal D).
$$
W każdym niezgodnym bloku $\mathcal C$ istnieje cykl nieparzysty.
Po usunięciu jego krawędzi wszystkie stopnie nadal są parzyste, a liczba
krawędzi jest nieparzysta. W rozkładzie reszty na cykle jest więc
drugi cykl nieparzysty. Nadajemy obu wagę bloku. Ponieważ w bloku
nie współdzielą krawędzi, wszystkie pojemności krawędzi są zachowane.
Argument obowiązuje także przy pakowaniu bloków z różnych rozkładów.

W drugą stronę, dla każdego pakowanego cyklu nieparzystego $O$
o wadze $b_O$ bierzemy wszystkie cykle z $\mathcal D$, które zawierają
co najmniej jedną krawędź $O$. Ich suma zawiera $O$, więc stanowią
blok niezgodny. Nadajemy mu wagę $b_O/n$, dodając wagi przy powtórzeniu
tego samego bloku. Dla ustalonego $C\in\mathcal D$ suma wag obciążających
$C$ nie przekracza
$$
\frac1n\sum_{e\in E(C)}\sum_{O\ni e} b_O\le1.
$$
Obie nierówności razem dają (2).

## 3. Spójny przykład dla każdej parzystej długości

Połóżmy $h=n/2\ge2$. Indeksy $i,r$ przebiegają $\mathbb Z/h\mathbb Z$.
Weźmy wierzchołki $u_i$ i drogi z dwoma krawędziami
$$
P_{i,r}=(u_i,v_{i,r},u_{i+1}).
$$
Wszystkie punkty $v_{i,r}$ są różne. Dla każdego $r$ sklejamy kolejno
drogi $P_{0,r},\ldots,P_{h-1,r}$ w cykl $A_r$. Dla $h=2$ używamy
dwóch różnych dróg między tymi samymi $u_0,u_1$.
Dla każdego $i$ dodajemy cykl $B_i$ z dwóch nowych dróg długości
$2,n-2$ między $u_i$ a $v_{i,i}$. Wszystkie wnętrza dodanych dróg
są nowe i rozłączne. Otrzymany graf jest prosty i spójny.

Pierwszy rozkład $\mathcal C$ składa się z $A_r,B_i$.
Każda para $A_i,B_i$ zawiera trójkąt z krawędzi $u_i v_{i,i}$
i drogi długości 2. Mamy $h$ rozłącznych par i tylko $2h$ cykli,
więc $\nu(\mathcal C)=h$.

W drugim rozkładzie $\mathcal D$ zostawiamy $B_i$, a zamiast $A_r$
używamy cykli
$$
A'_j=P_{0,j}\,P_{1,1+j}\cdots P_{h-1,h-1+j}\qquad(0\le j<h).
$$
Dla każdego $i$ permutujemy tylko kolejność wykorzystania $h$ dróg,
więc zbiór krawędzi jest ten sam. Po usunięciu $A'_0$ graf jest
dwudzielny. Wszystkie $u_i$ umieszczamy po jednej stronie, a wszystkie
$v_{i,r}$ z $r\ne i$ po drugiej. Teraz $B_i$ styka się z tą częścią
tylko w $u_i$, więc kolorowanie można rozszerzyć. Każda przeszkoda
w $\mathcal D$ musi zawierać $A'_0$. Cały graf jest niedwudzielny,
zatem $\nu(\mathcal D)=1$. Otrzymaliśmy równość w (2), a przy tym
$\omega(G)=2h=n$.

**Dokładna cena.** Przypiszmy wszystkim $u_i$ barwę A, a wszystkim
$v_{i,r}$ barwę B. Na każdej z dwóch nowych dróg w $B_i$ pierwszy
punkt od $u_i$ dostaje S. Resztę kolorujemy naprzemiennie od końca B.
Każda para $A_i,B_i$ daje profil $(2n-4,2,2)$ z [003](../003-parzyste/README.md).
Wspólna tabela trzech punktów o parametrze $1/(2n-4)$ osiąga (1).
W każdym cięciu w parze tracimy co najmniej dwie krawędzie, bo para
zawiera dwa rozłączne krawędziowo cykle nieparzyste. Jeśli zamienimy
wszystkie S na A, tracimy dokładnie po dwie krawędzie na parę. Stąd
$$
\operatorname{MaxCut}(G)=n^2-n,\qquad
\kappa_{\rm P}(G)=n^2-n+\frac{n}{4(n-2)}.
$$

Dla czterech kwadratów ten sam graf ma zatem pakowania o optymalnych
wagach 2 i 1 w zależności od rozkładu. Jego maksymalne cięcie wynosi 12,
a wartość $\kappa_{\rm P}$ wynosi $25/2$. Przy każdym $n$ można
skleić dowolnie wiele kopii całego przykładu tylko w $u_0$.
W pierwszym rozkładzie liczymy wszystkie pary jak wyżej. W drugim
usunięcie po jednym $A'_0$ w każdej kopii wystarcza do dwudzielności
i w każdej kopii mamy przeszkodę. Iloraz nadal wynosi $n/2$.

[Sprawdzian](sprawdz.py) odtwarza oba rozkłady, podziały i wartości
tabeli dla parzystych długości od 4 do 100. Dla $n=4$ sprawdza
wszystkie cięcia. Dla ogólnego $n$ optymalność wynika z dowodu.
