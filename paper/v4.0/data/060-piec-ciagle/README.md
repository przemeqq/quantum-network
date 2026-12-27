# 060 · Ciągły parametr dla pakowań pięciokątów

**Twierdzenie.** Przy [założeniach z 048](../048-wiele-piec/README.md)
dla każdego pakowania niezgodnych podrodzin pięciokątów o wadze $\nu>0$
i rzeczywistym ilorazie $\tau=t/\nu\ge9$ zachodzi
$$
\boxed{\displaystyle
\kappa_{\rm P}\le4t+\nu F(\tau)=4t+\frac{(t-\nu)^2}{4(3t+\nu)},
\qquad F(x)=\frac{(x-1)^2}{4(3x+1)}.}
$$
Nie ograniczamy rozmiaru podrodzin. W [057, §4](../057-piec-listy/README.md)
między kolejnymi liczbami całkowitymi pozostawał dodatkowy składnik.
Usuwamy go przez wybór parametru zależnego od najlepszego obwodu.

## 1. Który parametr wystarczy sprawdzić

Dla ustalonej dopuszczalnej pseudometryki $d$ niech $Y_C$ będzie obwodem
w skali $d$, $u=\max_C(Y_C-4)$ w całej rodzinie, $C_*$ cyklem osiągającym
maksimum oraz $b_C=4+u-Y_C\ge0$. Dla każdej niezgodnej podrodziny $B$
pokażemy
$$
\sum_{C\in B} b_C\ge xu-F(x)\qquad(x\in[9,\infty)). \tag{1}
$$
Przy $x=\tau$ mnożymy przez wagi podrodzin i sumujemy. Łączna waga
na cykl jest najwyżej 1, więc $\sum_C b_C\ge tu-\nu F(\tau)$,
co daje twierdzenie.

Z [004](../004-rownosc/README.md) mamy $u\le1/12$.
Wystarczy rozważyć $u<1/12$. Dla równości stosujemy (1) do $\alpha d$
przy $0<\alpha<1$ i bierzemy granicę $\alpha\to1$ przy każdym ustalonym $x$.
Skalowanie w dół zachowuje trójkąt, Ptolemeusza i test mas.

Prawa strona (1) ma pochodną $u-F'(x)$, gdzie
$$
F'(x)=\frac1{12}-\frac4{3(3x+1)^2}.
$$
Jeśli $u\le F'(9)=4/49$, maksimum wypada w 9 i wystarcza (1)
z [057](../057-piec-listy/README.md) przy $j=9$.
Inaczej maksimum wypada w jedynym $x>9$ spełniającym $u=F'(x)$.
Odtąd $x$ oznacza właśnie ten parametr. Mamy
$$
L=3+\frac4{x-1},\qquad s_0=\frac1{2L},\qquad
u=s_0-3s_0^2,\qquad 3<L<3.5.
$$

## 2. Dane do testów

Niech $D=d(P,Q)>0$ będzie średnicą całej tabeli. Jak w
[036, §1](../036-dlugie-greedy/README.md) piszemy
$$
\begin{gathered}
p=d/D,\quad s=\sqrt{1-D},\quad k=1/D-1,\qquad
M_z=(z+1)k+(1+k)/(4z),\quad M=M_L,\\
e_C=Y_C/D-4,\qquad \delta_z=M_z-e_{C_*}\ge0,\quad\delta=\delta_L .
\end{gathered}
$$
Z [019, §2](../019-piec/README.md) dostajemy $s<1/4$, gdyż
dla większych $s$ byłoby $u\le1/8-s^2\le1/16$.
Zatem $u\le s-3s^2$. Z porównania z $s_0-3s_0^2$ wynika
$$
1/7\le s_0\le s\le1/3-s_0\le4/21.
$$
Ponadto
$$
e_{C_*}=4k+(1+k)u,\qquad
\boxed{\delta=(L-3)\left(k-\frac{1+k}{4L^2}\right).} \tag{2}
$$
To ostatnie równanie pozwala badać cały przedział parametrów naraz.
Z $k\le16/425$ oraz $L\le3.5$ otrzymujemy
$$
k<0.038,\quad 0.165<M<0.245,\quad
\delta\le7/850<0.0083,\quad f=\sqrt{L\delta}<0.17.
$$
Dolna granica na $M$ wynika z $M\ge s/(1-s)\ge1/6$.
Dla górnej korzystamy z monotoniczności $M_z$ dla $z\ge L\ge1/(2s)$.

Przypuśćmy, że (1) jest fałszywa. Mamy
$xu-F(x)=D(M-x\delta)$ oraz $b_C=D(M-\delta-e_C)$.
Zatem $x\delta<M$ i dla **dowolnego** zbioru $r$ cykli z $B$ mamy
$$
\sum_{\text{wybrane }C}e_C>(r-1)M+(x-r)\delta. \tag{3}
$$
W szczególności $e_C>(x-1)\delta$ na każdym cyklu $B$ i na $C_*$.

Stosujemy barwy bliższych końców średnicy, przy remisach zawsze $P$.
Wszystkie wymienione cykle mają po jednej krawędzi jednobarwnej.
Istotnie, z (2) mamy
$$
e_C D> (x-1)\delta D=4(s^2-s_0^2)
\ge \frac83[s-1/6]_+.
$$
Ostatni krok dla $s>1/6$ wynika z $s_0\le1/3-s$.
Ponieważ $e_C\le M<1/2$, działają teraz wprost §§1, 3 i 4 z 019.

Jak w 036 oznaczamy bliższą i dalszą odległość do końców średnicy
przez $\ell_i,w_i$ w skali $p$. Niech
$h_i=\ell_i+w_i-1$, $t_i=\ell_i-h_i$, $m_i=\ell_i-h_i/2$.
Mamy $h_i\le\min(M,s/(1-s))\le0.236$. Dla $M\le0.2$ bierzemy
$H=0.2$, dla $M\ge0.2$ bierzemy $H=0.236$.
Wtedy $h_i\le H$, $\ell_i\le U=(1+H)/2$.

### Najlepszy cykl

Dla $C_*=(a,j,y,j',b)$ z krawędzią jednobarwną $ab$ niech
$A=m_a\ge B'=m_b$. Pokażemy $A\ge A_0=0.330$.
Z [026, §2](../026-lokalizacja/README.md) do (4) włącznie mamy
$$
f^2\ge [1/2-A-B']_+^2+(L-2)R_{ab},\qquad
R_{ab}=\ell_a+\ell_b-p_{ab}
\ge\max\{2AB'-(M+2\delta)^2/8,(2A-H)B'\}.
$$
Wystarczy do tego $(L-2)(1-H)>2f$ oraz
$\sum_{i\in C_*}h_i\le M+2\delta$ z 036.
Dla $B'\le A\le0.3$ minimum $[1/2-A-B']_+^2+2AB'$
wynosi $0.2^2$ według tego samego rachunku co w 026.
Tymczasem $L-2\ge1$ i $f^2+(M+2\delta)^2/8<0.2^2$.
Zatem $A>0.3$, więc $(L-2)R_{ab}\ge2fB'$.
Stąd $1/2-A\le B'+\sqrt{f^2-2fB'}\le f$ przy $f>0$.
Przy $f=0$ mamy $R_{ab}=0$, więc $B'=0$ i $A=1/2$.

Stosujemy testy przenoszenia masy z [036](../036-dlugie-greedy/README.md)
i [043](../043-wybor/README.md). Wystarcza opisany cykl $C_*$.
W [rozszerzeniu testu połowy masy](../036-dlugie-greedy/dziewiec.md)
potrzebne są $k<3/37$ i $e_{C_*}\ge(1+81k)/20$, co wynika z (2)
i $u\ge4/49$. Co więcej, z [004, (1)](../004-rownosc/README.md)
mamy $g_*\le L\delta/(L-2)<0.0289$, więc $e_{C_*}+2g_*<0.303<1/2$.
Z (2) w tym rozszerzeniu wynika $h_c+h_d+V<1/2$ w jego oznaczeniach.
Przy $S>1/2$ wystarczy zatem pierwszy przypadek §3, a gałąź odwołująca
się do 030 nie występuje. Testy nie wymagają całkowitości $x$.
Stosujemy tu dowód lokalnie. Liczba cykli w §1 rozszerzenia
służy wyłącznie do uzyskania wskazanych granic na $k,e_{C_*}$,
które powyżej wynikają wprost z wartości $u$.

## 3. Osiem układów świadków

Stosujemy [wybór zachłanny z 057, §2](../057-piec-listy/README.md)
na podrodzinie $B$. W każdym cyklu $(c,j,y,j',d)$ z krawędzią
jednobarwną $cd$ zabraniamy pozycji $j,y,j'$ w roli S.
W kolejności nierosnących $h_i$ wybieramy każdy dozwolony punkt bez
wybranego wcześniej sąsiada po krawędzi jednobarwnej.
Z niezgodności istnieje cykl $C_1$ o niepokrytej krawędzi $12$.
Do każdego jej końca dobieramy jeden cykl świadczący.
Typ D oznacza wcześniej wybranego sąsiada po krawędzi jednobarwnej,
typ J albo Y oznacza zakaz na pozycji $j$ lub $j'$ albo na pozycji $y$.

Przy dwóch różnych świadkach $C_0,C_2$ po zamianie stron wystarczają
DD, DJ, DY, JJ, JY, YY. W DD wybieramy $h_1\ge h_2$.
Przy wspólnym świadku zostają DY1 oraz JJ z jednym cyklem
(w kodzie `both`). Istotnie, oba końce mają tę samą barwę i nie mogą
mieć tej samej krawędzi do wcześniej wybranego sąsiada.
W przypadku wspólnego świadka wstawiamy formalnie za brakujący składnik
$M-\delta$. Dla każdej liczby $n\le x$ z (3) przy $r=2,3$ wynika
$$
\mathcal C=e_{C_0}+e_{C_1}+e_{C_2}-2M-(n-3)\delta>0. \tag{4}
$$
Pozostałe zbieżności punktów nie przeszkadzają. W testach dodajemy masy
w tym samym punkcie.

## 4. Nierówności dla całego przedziału

Rozdzielamy $L$ na trzy przedziały $[a,b]$.

| $n$ | $a$ | $b$ |
|---:|---:|---:|
| 9 | 3.4 | 3.5 |
| 11 | 3.25 | 3.4 |
| 17 | 3 | 3.25 |

Zawsze $b=3+4/(n-1)$, więc $n\le x$. W kodzie `L` oznacza $a$,
a `high` oznacza $b$. Parametry $k,\delta,M$ są osobnymi zmiennymi.
Dla $k_b=1/(4b^2-1)$ otrzymujemy
$$
\begin{gathered}
k\ge k_b,\qquad
\frac1{2b-1}+\left(a+1+\frac1{4a}\right)(k-k_b)\le M\le M_b,\\
(a-3)\left(k-\frac{1+k}{4a^2}\right)
\le\delta\le(b-3)\left(k-\frac{1+k}{4b^2}\right).
\end{gathered}
$$
Przy $k_b$ minimum funkcji $z\mapsto M_z$ wypada w $b$,
a współczynnik przy $k$ rośnie w $z\ge a$. To daje dolną granicę na $M$.
W oszacowaniu $\delta$ wystarcza (2), bo oba czynniki rosną,
a przy $L$ są nieujemne. Używamy też $4/49\le u\le1/12$ w (2).

### Stałe parametry testów

Stosujemy nierówności i oznaczenia z [036, §§2–4](../036-dlugie-greedy/README.md),
[043, §§1–4](../043-wybor/README.md) oraz [dodatku do 043](../043-wybor/dziewiec.md).
Przy dwóch kolejnych parach korzystamy ze wspólnego sąsiada z 043, §1.
W DY1 zachowujemy odrębne punkty. Zakresy długości oznaczamy
$\ell_i\in[l_i,u_i]$. W testach z dowolnym parametrem $z$ używamy siatki
$$
2.6,\ 2.9,\ 3.1,\ 3.3,\ 3.5,\ 4,\ 4.5,\ 5,\ 6,\ 7,\ 9.
$$
W (7) z 036 bierzemy pierwszych dziewięć wartości.
W przeniesieniu z pary z granicą $\eta\le h_j$ stosujemy $z=a$,
z drugą granicą oraz w dodatku do 043 stosujemy $z=3,a$.
Są to testy mas z zapasem $G$ z (7) w 036. Nie utożsamiamy $M_a$ z $M$.

### Testy przy zmiennym $z=L$

Poniższe zamiany osłabiają nierówności w kierunku potrzebnym do ograniczenia
$\mathcal C$ od góry.

* W (1) z 036 dla testu punktu bierzemy $r$ równe $1/4,1/2,3/4,1$
  razy $(a-2)/2$. Korzystamy z
  $\delta\ge r(h_i-(1+r)\ell_i/a)$.
  W dolnej granicy na $R$ z §3 w 036 używamy
  $t_i\ge\ell_i/2-2\delta/(a-2)$.
* W (4) z 036 używamy
  $r=3(a-2)(2A_0-H)/8$. Jest to co najwyżej obie dopuszczalne
  granice przy $L$. Dowód z przeniesieniem działa dla każdego mniejszego
  dodatniego $r$. Bierzemy
  $\overline T_i=(1+r)\ell_i-ah_i+(b/r+8/(3(a-2)))\delta$.
  Ten sam wybór działa w (5) z 036 oraz w ostatniej nierówności §3 z 043.
* W (1) z 043 kładziemy $r+s'=(a-2)/2$ z udziałem $r$ równym
  $1/4,1/2,3/4$. Koszt $c_z(r)$ rośnie dla $z\ge2(1+r)$,
  analogicznie dla $s'$. Po podzieleniu nierówności przez $L$
  obie wartości kosztu ograniczamy z góry przez wartości przy $b$,
  a mianownik w koszcie zastępujemy przez $a$.
* Dla pary $i,d$ piszemy $R=\ell_i+\ell_d-p_{id}$ i $S=h_i+h_d$.
  Przy $w=0$ w (7) z 036 mamy $G/L=M-S+R/L\le M-S+R/a$.
  Po przeniesieniu z $Q$ na sąsiada $j$ masy $r=0.6,1.1,1.6$
  dolna granica przyrostu po podzieleniu przez $L$ wynosi
  $$
  r\big((1-1/a)h_j+x_j/b-(1/a-1/b)\ell_j-r\ell_j/a\big).
  $$
  Użyliśmy $x_j/L\ge x_j/b-(1/a-1/b)\ell_j$, bo $x_j\ge-\ell_j$.
* W (1) z dodatku do 043 stosujemy też $z=L,w=0,s'=1.5$ oraz
  $r=0.4,0.65,0.85,1.05,1.3$. Po podzieleniu przez $L$ otrzymujemy
  $$
  \begin{aligned}
  M-h_0-h_1+R_{01}/a\ \ge{}&
  r\left(h_2-\frac{(1+r)\ell_2+R_{12}}a\right)
  -rs'u_2\ell_j/a\\
  &+s'\left(h_j-\frac{u_d h_j+H t_j+s'\ell_j}a
           +\frac{x_j}b-(1/a-1/b)\ell_j\right),
  \end{aligned}
  $$
  gdzie $d$ jest drugim końcem pary 01 względem sąsiada $j$.
  Zastąpienia stosujemy do nieujemnych składników kosztu.
* W cyklu blokującym stosujemy §4 z 036. Współczynnik
  $(L-2)/L$ przy dolnej granicy na $g_C$ zmniejszamy do $(a-2)/a$.
  W drugiej nierówności tego paragrafu dla każdego składnika $cX/L$
  z $X\ge0$ podstawiamy mianownik $a$ przy $c<0$ i $b$ przy $c\ge0$.
  W szczególności przy $h_j$ składnik z mianownikiem ma licznik
  $r_j(U-1-w)h_j\le0$. W poprawce z 043, §4 możemy wybrać dowolne
  $\beta_j$ od zera do granicy z 043. Bierzemy
  $\beta_j=\min(r_j,U(a-1-w),a-r_j)$ i dodajemy
  $\beta_j(h_j/b-Ht_j/a)$. Warunek $r_j+(L-1-w)U\le L$
  wystarczy sprawdzić w $a$, co robi skrypt.

## 5. Kontrola certyfikatów

[Sprawdzian](sprawdz.py) korzysta z arytmetyki form i podziałów przedziałów
z 036. Współrzędne 0–34 mają znaczenie z §5 w 036 ze zmianą wspólnego
sąsiada z §5 w 043. Pod indeksem 35 dochodzi $M$.

Przy blokadzie punktu 2 przez J albo Y zostawiamy z DJ albo DY
tylko parę 12 oraz dane cyklu blokującego. Odrzucamy każdy wiersz
z indeksem $0,4,8,9,11,12,31$. Usuwa to również warunek $h_1\le h_0$.
Zachowane nierówności dotyczą tylko pojedynczych punktów, pary 12
i cyklu blokującego. Przy punkcie 1 jako sąsiada bierzemy teraz
po prostu sąsiada z cyklu pary 12. Drugi taki układ, gdy jest potrzebny,
odwracamy przez zamianę punktów 1 i 2 wraz z ich sąsiadami.
Odrębne dane drugiego świadka zajmują wolne współrzędne według mapy
`order` w skrypcie. Przy wspólnym świadku blokującym oba końce na
$j,j'$ utożsamiamy $j'$ z 1 i $\rho/2$ z $R_{12}/2$.

[Dane](wagi.json.gz) zawierają 48 drzew dla trzech zakresów $L$,
dwóch wartości $H$ i ośmiu układów. Podziały zakresów długości
w połowie działają jak w 036. W liściu po liczbie $-1$ następuje lista
trójek (indeks, licznik, mianownik). Dla form $B_i\le0$ sprawdzian
odejmuje od $\mathcal C$ kombinację $\sum_i w_iB_i$ o dodatnich
wymiernych wagach. Każda współrzędna jest nieujemna, w tym
$e_C$ z (3) oraz w DY1 zapisana suma $\xi_j+\ell_j$ z trójkąta.
We wszystkich **608 liściach** każdy współczynnik pozostałej formy
jest niedodatni. Zatem $\mathcal C\le0$, wbrew (4).
Kończy to dowód (1) i twierdzenia.

Wagi znaleziono programowaniem liniowym i odtworzono na ułamkach
z aktywnych równań. Do weryfikacji wystarcza standardowa biblioteka Pythona.
Z katalogu głównego uruchom

    python -B -X utf8 paper/v4.0/data/060-piec-ciagle/sprawdz.py
