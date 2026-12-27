# 050 · Dwa środki przy nieparzystym cyklu i małe podrodziny w H47

Przyjmujemy [oznaczenia z 048](../048-wiele-piec/README.md).
Dla dowolnej dopuszczalnej tabeli o średnicy $D=d(P,Q)>0$ piszemy
$$
p=d/D,\qquad h_v=p_{vP}+p_{vQ}-1,\qquad
M_z=\frac{(z+1)(1-D)+1/(4z)}D.
$$
Dla zbioru krawędzi $F$ oznaczamy $p(F)=\sum_{ij\in F}p_{ij}$.

## 1. Dwie gwiazdy na tej samej obręczy

Niech $F$ składa się z cyklu na $m=2k+1\ge3$ wierzchołkach $v_i$
oraz wszystkich krawędzi łączących te wierzchołki z dwoma dodatkowymi
punktami $b_0,b_1$. Jest to $3m$ krawędzi. Dla dowolnego $z\ge 1+1/k$
zachodzi
$$
\boxed{p(F)\le 2m+(m-1)M_z.} \tag{1}
$$
Przy $m=3$ jest to $K_5$ bez jednej krawędzi. Przy dowolnym $m$
otrzymujemy rozszerzenie [dowodu z 019](../019-piec/rodzina.md).
Nie potrzebujemy dodatkowych wierzchołków $z_i$ z tamtej pracy.
Parametr $z$ nie ma górnej granicy.

**Dowód.** Niech $R$ oznacza obwód cyklu w skali $p$.
Dla jednego z dwóch punktów $b$ połóżmy
$$
Y=R+2\sum_i p_{bv_i},\quad E=Y-2m,\quad
J=(k+1)h_b+\sum_i h_{v_i}.
$$
Dla trzech punktów $a,b,c$ mamy
$p_{ab}+p_{bc}+p_{ca}\le 2+h_a+h_b+h_c$.
To nierówność $g\ge0$ z [004](../004-rownosc/README.md) dla trójkąta.
Można ją też uzyskać bezpośrednio. Dla $H=h_a+h_b+h_c\ge1$
wystarcza średnica. W pozostałym przypadku piszemy
$x_i=p_{iP}-p_{iQ}$, $|x_i|\le1-h_i$.
Z Ptolemeusza $2p_{ij}\le (1+h_i)(1+h_j)-x_ix_j$.
Suma $\sum_{i<j}x_ix_j$ jest afiniczna osobno w każdym $x_i$,
więc wystarczy jej minimum na rogach $x_i=\pm(1-h_i)$.
Tam $|\sum_i x_i|\ge1-H$ z nieparzystości liczby znaków, a więc
$$
2\sum_{i<j} x_ix_j
\ge (1-H)^2-\sum_i(1-h_i)^2
=2\sum_{i<j}h_i h_j-2.
$$
Po zsumowaniu nierówności Ptolemeusza otrzymujemy żądane ograniczenie.
Stosujemy je do trójkątów $b,v_i,v_{i+1}$. Każdy punkt obręczy
występuje dwukrotnie, punkt $b$ występuje $m$ razy. Stąd
$$
E\le 2\sum_i h_{v_i}+m h_b\le 2J. \tag{2}
$$

Nadajmy masę 1 na każdym $v_i$ oraz $k+1$ na $b$.
Energia $\sum_{i<j}w_iw_jp_{ij}$ wynosi co najmniej $(k+1)Y/2$.
Istotnie, suma odległości po parach na samej obręczy jest co najmniej
$(k+1)R/2$. Jak w 019, w każdym wierszu od $v_i$ liczymy obie krawędzie
przy $v_i$. Pozostałe $2k-2$ punkty parujemy kolejno wzdłuż cyklu
i stosujemy trójkąt przez $v_i$. Po zsumowaniu każdy bok występuje
$k+1$ razy, a każdą parę punktów liczymy dwa razy.

Dodajemy masę $u=kz-k-1\ge0$ na każdym z $P,Q$.
Jeżeli punkty się pokrywają, masy dodajemy.
Całkowita masa to $k(2z+1)$. Z testu mas i (2) mamy
$$
\begin{aligned}
k^2(z+1/2)^2/D
&\ge (k+1)Y/2+u(3k+2+J)+u^2\\
&\ge k^2z(z+1)+kzE/2 .
\end{aligned}
$$
Stąd $E\le 2k M_z$. Średnia dwóch wartości $Y$ dla $b_0,b_1$
to dokładnie $p(F)$, co dowodzi (1).

## 2. Kryterium dla ułamkowego pakowania

Niech $B$ będzie podrodziną $a$ rozłącznych krawędziowo pięciokątów.
W ich sumie pakujemy z nieujemnymi wagami następujące podgrafy.
Suma wag podgrafów przez każdą krawędź ma być najwyżej 1.

| Podgraf | Liczba $r$ | Liczba $b$ | Dolna granica na $\lvert F\rvert-p(F)$ |
|---|---:|---:|---:|
| Cykl długości 3, 5 lub 7 | 1 | 0 | $1-M_z$ |
| $K_4$ | 2 | 1 | $2-M_z$ |
| Cykl długości $m$ i dwie pełne gwiazdy z §1 | $m$ | 1 | $m-(m-1)M_z$ |

Pierwszy wiersz dla $z\ge3$ daje [004, (1)](../004-rownosc/README.md).
W drugim test mas jednostkowych daje $p(K_4)\le 4/D$ i korzystamy
z $4(1-D)/D\le M_z$. Trzeci wiersz to (1).

**Kryterium.** Załóżmy $D\ge7/8$. Jeżeli sumy ważone liczb $r,b$ wynoszą odpowiednio
co najmniej $a,1$, to dla każdego $z\ge3$ zachodzi
$$
\sum_{C\in B}(p(E(C))-4)\le(a-1)M_z . \tag{3}
$$
Rzeczywiście, gdy $M_z\le1$, każda krawędź wnosi nieujemną stratę
$1-p_{ij}$. Suma strat na $5a$ krawędziach wynosi co najmniej
$a(1-M_z)+M_z$ z tabeli. Jeśli $M_z>1$, stosujemy ten sam dowód
dla $z=3$, bo $M_3\le2/3<M_z$. To wystarcza do (3).

W zastosowaniu do H47 założenie o średnicy nie ogranicza wyniku.
Dla $D<7/8$ z [004, (1)](../004-rownosc/README.md)
przy $z=2$ każdy obwód w skali $d$ jest co najwyżej $4+1/8-(1-D)<4$.

W konsekwencji w twierdzeniu z 048 można użyć dowolnych niezgodnych
podrodzin spełniających kryterium, także rozmiarów **od 3 do 31**.
W wariancie mieszanym z §7 pracy 048 przypisujemy koszt $r_B$ każdej
podrodzinie osobno. Koszt wynosi $\min(|B|,32)$ dla podrodzin spełniających
kryterium, a dla par wynosi 2. Dla pozostałych wynosi 32.
Wymagamy $\sum_B\lambda_B r_B\le t$. Gdy żadna podrodzina
nie wymaga dopełnienia, warunek wynika z ograniczenia wag na cykl.
Pakowania podgrafów budujemy osobno wewnątrz każdej podrodziny.

## 3. Przykłady i ograniczenie metody

* Każdy rdzeń z [019](../019-piec/rodzina.md) spełnia kryterium na mocy
  jednego podgrafu z §1. Możemy dołączyć dowolne następne pięciokąty
  i policzyć je w pierwszym wierszu. Dla trójki z
  [005](../005-nieparzyste/pieciokaty.md) wystarczy obręcz $0,4,6$
  oraz środki $1,3$.
* Trzy cykle $(0,1,2,3,4)$, $(0,5,1,6,2)$, $(0,3,7,8,6)$ zawierają
  $K_4$ na $0,1,2,6$ i rozłączny z nim krawędziowo trójkąt na $0,3,4$.
  Nie ma tu podgrafu $K_5$ bez jednej krawędzi.
* Dla trójki $(0,1,2,3,4)$, $(0,5,2,6,7)$, $(0,8,3,6,9)$
  nie istnieje wspólne kolorowanie. Suma zawiera tylko jeden trójkąt.
  Każdy podgraf z dodatnią liczbą $b$ wymaga co najmniej czterech
  trójkątów. Kryterium nie rozstrzyga tego przykładu.

[Skrypt](sprawdz.py) sprawdza rachunek wielomianowy z §1, parowanie
wierszy dla małych obręczy oraz wszystkie kolorowania w przykładach.

## 4. Suma po wszystkich parach i przykład z jednym trójkątem

**Lemat.** Dla dowolnych $2r+1$ punktów, również z powtórzeniami, przy
$z\ge r\ge1$ i $M_z\le1$ suma $S$ wszystkich odległości po nieuporządkowanych
parach w skali $p$ spełnia
$$
S\le r(r+1)+rM_z. \tag{4}
$$
Niech $H=\sum_i h_i$. Dając masę 1 na każdym punkcie oraz po $z-r$
na $P,Q$, dostajemy
$$
S+(z-r)(2r+1+H)+(z-r)^2\le(z+1/2)^2/D,
$$
czyli $S\le r(r+1)+zM_z-(z-r)H$. To wystarcza dla $H\ge M_z$.
Przy $H\le M_z\le1$ stosujemy rachunek ze znakami z §1.
Na rogach nadal $|\sum_i x_i|\ge1-H$, więc
$2\sum_{i<j}x_ix_j\ge2\sum_{i<j}h_i h_j-2r$.
Po zsumowaniu nierówności Ptolemeusza dostajemy
$S\le r(r+1)+rH$. To kończy dowód (4).

**Zastosowanie.** W ostatniej trójce z §3 oznaczmy $b=0$.
Poza trójkątem na $2,3,6$ mamy po dwie drogi długości dwa od $b$
do każdego punktu trójkąta. Ich wierzchołki wewnętrzne to odpowiednio
$\{1,5\}$, $\{4,8\}$ i $\{7,9\}$. Dla każdego $i\in\{2,3,6\}$
wybieramy dłuższą drogę $b,x_i,i$, przy remisie dowolną.
Wówczas (3) dla tej trójki zachodzi, jeśli dla każdej pary $i,j$
spełniony jest przynajmniej jeden z warunków
$$
p_{x_i x_j}\le1/2,\qquad p_{bi}+p_{bj}\le1 .
\tag{5}
$$
Jest to warunek dotyczący tabeli. Nie zakładamy, że zachodzi automatycznie.
Jak w §2 wystarczy $D\ge7/8$ i parametr $z\ge3$ o $M_z\le1$.

Piszemy $a_i=p_{bi}$, $u_i=p_{b x_i}=1-t_i$, $v_i=p_{i x_i}$,
$w_{ij}=p_{i x_j}$ oraz $X_{ij}=p_{x_i x_j}$.
Tutaj $t_i$ oznacza tylko stratę na pierwszej krawędzi wybranej drogi.
Ptolemeusz daje $u_jv_i\le a_i X_{ij}+u_i w_{ij}$, więc
$v_i-w_{ij}\le a_i X_{ij}+t_j$. Z trójkąta oraz (5)
$$
(a_i+a_j-1)X_{ij}\le (a_i+a_j-p_{ij})/2.
$$
Dodajemy nierówności dla obu kierunków pary, otrzymując
$$
v_i+v_j-w_{ij}-w_{ji}
\le X_{ij}+(a_i+a_j-p_{ij})/2+t_i+t_j .
$$
Oznaczmy obwód trójkąta przez $R$, a sumy $a_i,u_i,v_i$ przez
$A,U,V$. Dla siedmiu punktów $b,i,x_i$ suma po wszystkich parach wynosi
$$
\begin{aligned}
S&=R+A+U+V+\sum_{i<j}X_{ij}+\sum_{i\ne j}w_{ij}\\
 &\ge \tfrac32 R+3(U+V)-6 .
\end{aligned}
$$
Łączny obwód trzech pięciokątów jest najwyżej $R+2(U+V)$.
Z (4) dla $r=3$ wynika $R+2(U+V)\le12+2M_z$, co daje tezę.

## 5. Kontrprzykład do bezwarunkowej nierówności lokalnej

Zachowajmy ostatnią trójkę z §3, lecz pomińmy (5).
Przypiszmy punktom $0,\ldots,9$ kolejno pozycje
$$
(\mathrm A,\mathrm S,\mathrm B,\mathrm A,\mathrm B,
 \mathrm S,\mathrm S,\mathrm B,\mathrm B,\mathrm B).
$$
Przy $0<q\le1$ przyjmijmy
$$
p_{\mathrm{AB}}=p_{\mathrm{BS}}=1,\quad p_{\mathrm{AS}}=q,\quad
D=1-q/4,\quad d=Dp .
$$
Są tylko trzy pozycje, więc Ptolemeusz zachodzi, a nierówności trójkąta
są bezpośrednie. W teście mas normalizujemy sumę wag do 1 i oznaczamy
łączną masę w A i S przez $x$. Iloczyn mas na tych dwóch pozycjach
wynosi co najwyżej $x^2/4$. Zatem
$$
4\sum_{i<j} w_i w_j d_{ij}
\le 4D(x(1-x)+qx^2/4)=1-(1-2Dx)^2\le1 .
$$
Każdy z trzech pięciokątów ma cztery krawędzie długości 1 w skali $p$
i jedną długości $q$. Przy $q=1/4$ mamy $D=15/16$ i
$$
\sum_{C\in B} e_C=3/4>32/45=2M_3.
$$
Zatem (3) bez dodatkowego założenia zawodzi nawet przy $D>7/8$.
Tutaj $s=1/4$, więc $3=\max(3,1/(2s))$ minimalizuje $M_z$ dla $z\ge3$.

**Zakres tego argumentu.** Pełny wynik dla H47 podano później
w [083](../083-wszystkie-pakowania/README.md). W powyższej tabeli obwód łączny
w skali $d$ wynosi $(12+3q)(1-q/4)=12-3q^2/4<12$. Ponadto dla pakowania
tej jednej trójki $t=3,\nu=1$ parametr $(3t+\nu)/(t-\nu)$ wynosi 5.
Przykład wyklucza metodę wymagającą (3) dla każdej średnicy i każdego
$z\ge3$. Nie wyklucza dowodu, który uwzględnia ograniczenie na średnicę
wynikające ze średniego obwodu całej rodziny.

## 6. Dokładna granica kontrprzykładów na trzech pozycjach

W tym paragrafie zmieniamy oznaczenie i piszemy $q=1-D$.
Niech $7/8\le D<1$, $L_0=\max(3,1/(2\sqrt q))$.
Rozpatrujemy wszystkie niezgodne podrodziny $B$ rozmiaru $a\ge2$,
których punkty leżą w najwyżej trzech pozycjach. Reszta globalnej tabeli
może zawierać dowolnie wiele pozycji.

**Próg.** Nierówność (3) dla $z=L_0$ może być fałszywa dokładnie wtedy, gdy
$$
q>\frac{8-\sqrt{51}}{18}.
\tag{6}
$$
Trójka z ostatniego przykładu w §3 wystarcza dla każdego $q$ z tego zakresu.

**Redukcja do trzech cykli.** Pary obejmuje 048. Jeżeli jakiś cykl ma
krawędź długości zero, to jego $e_C\le0$ i (3) wynika z $e_C\le M_z$
dla pozostałych. W przeciwnym razie każdy cykl używa trzech pozycji.
Każdy typ krawędzi występuje nieparzystą liczbę razy, gdyż stopnie
trzech pozycji po zliczeniu wystąpień są parzyste. Zatem liczby
wystąpień wynoszą $3,1,1$. Jeśli powtarza się wszędzie ta sama para,
trzecia pozycja występuje raz na każdym cyklu i może być wspólnym S.
Wybieramy więc dwa cykle o różnych powtarzanych parach oraz dowolny trzeci.
Wystarczy oszacować tę trójkę, bo $e_C\le M_z$ na innych cyklach.

Liczby krawędzi trójki to $(7,5,3)$ lub $(5,5,5)$ po uporządkowaniu.
Przy odległościach $d_1\ge d_2\ge d_3$ jej obwód w skali $d$
wynosi więc co najwyżej $7d_1+5d_2+3d_3$.
Osiągamy te liczby w trójce z §3, nadając pozycje
$(\mathrm B,\mathrm S,\mathrm A,\mathrm B,\mathrm A,\mathrm S,
\mathrm S,\mathrm A,\mathrm A,\mathrm A)$ i przyjmując kolejno
odległości $\mathrm{AB},\mathrm{AS},\mathrm{BS}$.

**Dokładne maksimum dla ustalonego $d_1$.**
Piszemy $d_1=1-Q\le D$, $b=d_2/d_1=1-v$, $c=d_3/d_1=h+v$,
$h=b+c-1\ge0$. Przy $c=0$ wystarcza przypadek zerowej krawędzi.
Test wszystkich mas na tych trzech pozycjach jest równoważny
$$
h^2\le4Qbc . \tag{7}
$$
Istotnie, przy masie $x$ na S oraz masach $(1-x+w)/2,(1-x-w)/2$
na A, B lewa strona testu po podzieleniu przez $d_1$ wynosi
$$
1+2hx-(4bc-h^2)x^2-(w-(b-c)x)^2.
$$
Maksimum wypada przy $x=h/(4bc-h^2)$ i $w=(b-c)x$.
Mianownik jest dodatni, a $x+w\le1$ wynika z $h\le 2c$.
To daje (7).

Maksymalizujemy $(1-Q)(12+3h-2v)$.
Jeśli $0<Q\le1/4$ i $h\le4Q$, wystarcza $h=4Q,\ v=0$.
Dla $h\ge4Q$ najmniejsze dopuszczalne $v$ spełnia
$$
2v=1-h-\sqrt{(1+h)^2-h^2/Q}.
$$
Stąd maksymalizujemy $4h-1+\sqrt{(1+h)^2-h^2/Q}$
jako nadwyżkę nad 12 w skali $d_1$. Funkcja jest wklęsła.
Jej pochodna w $h=4Q$ przy $Q<1/4$ wynosi
$(1-12Q)/(1-4Q)$. Dla $Q\ge1/12$ wystarcza zatem $v=0$
(przy $Q=1/4$ już $h=1$). Dla $Q\le1/12$ maksimum jest w punkcie
$$
y=\sqrt{1+15Q},\qquad h=\frac{Q(1+4/y)}{1-Q},\qquad
v=\frac{1-h-1/y}{2}.
\tag{8}
$$
Rzeczywiście, pierwiastek w poprzednim wzorze wynosi $1/y$,
więc pochodna znika. Mamy $v\ge0$, gdyż
$(1-2Q)^2y^2-(1+3Q)^2=5Q(1-Q)(1-12Q)\ge0$.
Ponadto $b-c=1/y$, a $h\ge4Q$ wynika z (7) z równością i $bc\ge h$.

Otrzymaliśmy dokładną granicę na obwód w skali $d$
$$
f(Q)=
\begin{cases}
11-7Q+\sqrt{1+15Q},&0\le Q\le1/12,\\
12-12Q^2,&1/12\le Q\le1/4,\\
15(1-Q),&1/4\le Q\le1 .
\end{cases} \tag{9}
$$
Ostatni wiersz daje trójkąt równoboczny.
Dla $Q=0$ granicę rozumiemy z dopuszczeniem pozycji zbieżnych.
W całym zakresie $f(Q)\le12+1/420$, z maksimum przy
$\sqrt{1+15Q}=15/14$. Funkcja maleje od $Q=1/36$.
Dlatego dla $q\ge1/36$ wystarczy $Q=q$. Powyższe konstrukcje osiągają
wtedy $f(q)$ bez dodatkowych pozycji.

**Porównanie z (3).** Przy $q\ge1/36$ granica z (3) w skali $d$
wynosi $12+1/6-4q$. Dla $q\le1/12$ przekroczenie jest równoważne
$\sqrt{1+15q}>7/6+3q$, czyli $9q^2-8q+13/36<0$.
Daje to (6). Dla $1/12\le q\le1/8$ nierówność
$12-12q^2>12+1/6-4q$ zachodzi na obu końcach i pomiędzy nimi.

Przy $1/49\le q\le1/36$ granica wynosi $12+2\sqrt q-10q$.
Jest większa od $12+1/420$, co wystarczy sprawdzić na końcach
przez wklęsłość w $\sqrt q$. Dla $q\le1/49$ używamy rozbicia
$$
7d_1+5d_2+3d_3=(3d_1+d_2+d_3)+(4d_1+4d_2+2d_3).
$$
Pierwszy nawias to obwód pomocniczego pięciokąta na pozycjach
$A,B,A,B,S$ po takim nazwaniu pozycji, by $d_1=d(A,B)$.
Wierzchołki mogą zajmować te same pozycje, więc obwód jest najwyżej $D(4+M_{L_0})$.
Drugi nie przekracza 8 z testu mas $2,1,1$.
Ponieważ $DM_{L_0}=\sqrt q+q\ge8q$, suma jest najwyżej
$D(12+2M_{L_0})$. To kończy dowód progu.

## 7. Co zmienia wspólna średnica i najlepszy obwód

Niech $\nu>0$, $\tau=t/\nu\ge2$, $L=(3\tau+1)/(\tau-1)$.
W ewentualnym kontrprzykładzie do H47 średni obwód przekracza
$4+1/[L(L+1)]$. Dla $q=1-D\le1/16$ test pojedynczego cyklu daje
więc konieczny warunek
$$
\sqrt q-3q>1/[L(L+1)]. \tag{10}
$$
Nawet (10) razem ze związkiem $L,\tau$ nie zapewnia lokalnej granicy
$\sum_{C\in B}e_C\le (|B|-1)M_L$.

Weźmy $\tau=12$, $L=37/11$ i w (8) przyjmijmy
$$
Q=q=3473/61440,\qquad y=87/64,\qquad
b=4832/4901,\qquad c=3680/14703.
$$
Zachodzi (10), lecz dla trójki z §6 mamy
$$
f(q)-D(12+2M_L)=899/25006080>0.
$$
Można dołączyć dziewięć pięciokątów spotykających się z trójką tylko
w jednym wspólnym punkcie, z pozostałymi punktami prywatnymi.
Każdy taki cykl można zgodnie pokolorować przy dowolnym kolorze
wspólnego punktu. Każda para cykli rdzenia ma najwyżej trzy wspólne
wierzchołki i jest zgodna z [005](../005-nieparzyste/pieciokaty.md).
Każda niezgodna podrodzina musi zawierać cały rdzeń, więc rzeczywiście
$t=12,\nu=1$. Dodatkowe punkty można umieścić na tych samych trzech pozycjach.
Warunek (10) jest tylko warunkiem koniecznym. Dla $t=12,\nu=1$
[045](../045-wzor/README.md) wyklucza przekroczenie H47 na tym grafie.

**Informacja z $g$ i $\Phi$.** W skali $p$ oznaczmy
$g_C=\sum_{i\in C}h_i-e_C$ oraz
$\phi_C=\sum_{\{i,j\}\subset C}p_{ij}-2\sum_{ij\in E(C)}p_{ij}+2$.
To wielkości z [004](../004-rownosc/README.md) podzielone przez $D$.
W konstrukcji (8) z końcami średnicy A, B jedynie pozycja S ma wysokość
$h$. Zliczenie par daje

| Powtarzana para | Liczba cykli | $e_C$ | $g_C$ | $\phi_C$ |
|---|---:|---:|---:|---:|
| AB | 2 | $h$ | 0 | 0 |
| AS | 1 | $h-2v$ | $h+2v$ | $2v$ |

Tabela działa też dla $v=0,\ h=4q$ w drugim wierszu (9).
W tej gałęzi wszystkie $\phi_C$ znikają. Przy $q=1/8$ na cyklu
z powtarzaną parą AS mamy nawet $(3-2)g_C+\phi_C=3(M_3-e_C)$.
Dodatni $g_C$ wciąż wykrywa różnicę między cyklami, mimo że ich
obwody są wtedy identyczne. Samo zachowanie obu składników
w teście (1) z 004 nie może dowieść fałszywej nierówności lokalnej.

**Krok wystarczający po zsumowaniu.** Niech $Y_C$ oznacza obwód w skali
$d$, $u=\max_C(Y_C-4)$ w całej rodzinie, $d_C=M_L-e_C$ i
$\delta=\min_C d_C$. Wystarczy wykazać dla każdej użytej podrodziny $B$
$$
\sum_{C\in B}(d_C-\delta)\ge M_L-\tau\delta . \tag{11}
$$
Po zsumowaniu z wagami i dodaniu $t\delta$ otrzymujemy
$\sum_C d_C\ge\nu M_L$. Równoważna postać (11) przy $a=|B|$ to
$$
\sum_{C\in B}(Y_C-4)+(\tau-a)u
\le F(\tau)=\frac{(\tau-1)^2}{4(3\tau+1)} .
$$

Dla wszystkich podrodzin na najwyżej trzech pozycjach (11) jest prawdziwa
w zakresie potrzebnym dla H47, nawet gdy poza podrodziną tabela ma dowolnie
wiele pozycji. Można założyć $u>0$, bo inaczej H47 jest oczywista.
Mamy też $u\le1/12$. Jeśli choć jeden cykl ma $Y_C\le4D$, jego
$d_C-\delta\ge M_L-\delta$ wystarcza do (11). Dla niezgodnej pary
wystarcza (1) z 048, bo $\tau\ge2$. W pozostałych przypadkach wybieramy
trójkę z §6 i używamy (9). Jej nadwyżka nad 12 wynosi najwyżej $1/420$,
a pozostałe $a-3$ cykle wnoszą najwyżej $(a-3)u$. Stąd
$$
\sum_{C\in B}(Y_C-4)+(\tau-a)u
\le 1/420+(\tau-3)u
\le 1/420+[\tau-3]_+/12 <F(\tau).
$$
Ostatni krok wynika z
$F(\tau)=\tau/12-7/36+4/[9(3\tau+1)]$ i monotoniczności dla $\tau\ge2$.
W szczególności wystarczy obecność w $B$ **dowolnych trzech cykli**
o łącznym obwodzie najwyżej $12+3/56$, nawet bez ograniczenia liczby pozycji.
Dla $\tau\ge3$ wystarcza $3/56<1/18$. Przy $2\le\tau<3$ korzystamy dodatkowo
z $u>F(\tau)/\tau$ w kontrprzykładzie i
$3F(\tau)/\tau\ge3/56$.
