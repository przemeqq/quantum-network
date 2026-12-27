# 018 · Siedmiokąty i ścieżka długości co najmniej trzy

Przyjmijmy $n=7$, $t\ge2$ i założenie o przekroczeniu progu
$T=6t+(t-1)^2/[4(5t+1)]$ z [014, §1](../014-obrecz/README.md).
Zachowujemy tamte oznaczenia, w tym $L=5+6/(t-1)$, $M$, $e_C$,
$l_i,w_i,h_i,t_i,m_i,R_{ij},K_{ij}$ oraz $\xi_i$.
Po wyborze bliższego końca średnicy każdy siedmiokąt ma jedną
krawędź jednobarwną. Graf tych krawędzi jest dwudzielny.

**Twierdzenie.** W tym grafie nie ma prostej ścieżki
$f,y_1,\ldots,y_{2k},g$ dla $k\ge1$, której oba końce są zablokowane.
Punkt nazywamy zablokowanym, gdy na którymś siedmiokącie leży poza
końcami jego krawędzi jednobarwnej.

Pozostałą możliwość, $k=0$, bada [017](../017-siedem-krotka/README.md).
Oba przypadki razem wystarczają na mocy [015, §1](../015-sciezki/README.md).

## 1. Rozdzielenie mas

Przypuśćmy, że mamy taką ścieżkę. Jej krawędzie pochodzą z $2k+1$
różnych siedmiokątów. Pozostałe $j=t-2k-1$ siedmiokątów nazwiemy
zewnętrznymi. Każdemu z końców $f,g$ przypiszmy jeden siedmiokąt,
który go blokuje. Niech $F_C$ oznacza zbiór punktów przypisanych do $C$.
Dopuszczamy wszystkie zbieżności punktów z różnych cykli. W każdym teście
sumujemy masy wystąpień tego samego punktu.

Liczbę $z$ wybieramy z tabeli, a potem kładziemy
$a=(1+z)/2$, $r=(1-z)/j$ przy $j>0$, $r=0$ przy $j=0$.
W szczególności $jr=1-z$.

| Zakres | $z$ |
|---|---:|
| $j=0$ lub $k\ge4$ | $1$ |
| $k=1$ oraz $j=1,2,3$ | odpowiednio $1/2,1/3,1/5$ |
| $k=1$ oraz $j\ge4$ | $0$ |
| $k=2,3$ oraz $j=1$ | $3/4$ |
| $k=2,3$ oraz $j\ge2$ | $7/20$ |

W teście wspólnym dla ścieżki na każdy koniec przeznaczamy masę $a$.
W każdym zewnętrznym teście oba końce dostaną po $r$. Wybór proporcji
sprawia, że po zsumowaniu znikają wyrazy liniowe w $h_f,h_g$.

Niech $H$ będzie górną granicą $s/(1-s)$ zgodnie z §5 i $u=(1+H)/2$.
Mamy $h_i\le H$, $l_i\le u$, a dla punktów różnych barw $\xi_i\le l_i h_J$
przy sąsiedzie $J$. Dla krawędzi jednobarwnej $cd$ używamy jak w 016

$$
e_C\le h_c+h_d-R_{cd}+\xi_c+\xi_d-\mathcal B. \tag{1}
$$

Po usunięciu $cd$ i obu krawędzi obok pozostaje ścieżka na pięciu
wierzchołkach. Jej wybrane krawędzie dają w $\mathcal B$ sumę strat
$1-p_{ij}$. Każdemu $i\in F_C$ możemy przypisać stratę co najmniej
$t_i-Hl_i$. Ponadto możemy wziąć po jednej krawędzi przy każdym z co
najwyżej dwóch sąsiadów $J$ z dodatnią poprawką, jeśli $J\notin F_C$.
Wymaga to najwyżej czterech krawędzi. Kierujemy ścieżkę do wierzchołka
bez przydziału i korzystamy z wychodzących krawędzi. Każdy $J$ jest
końcem tej ścieżki, więc otrzymuje jedyną krawędź przy nim. Dla $J\in F_C$
stratę wliczamy tylko raz.

## 2. Wspólny test dla ścieżki

Niech $P$ będzie bliższym końcem średnicy dla wszystkich punktów ścieżki.
Zaczynamy od mas $k(L+1),kL$ na $P,Q$. Przenosimy z $P$ po jednej
jednostce do $y_1,\ldots,y_{2k}$ i po $a$ do $f,g$. Niech
$A=\{y_1y_2,\ldots,y_{2k-1}y_{2k}\}$, a $B$ będzie resztą krawędzi
ścieżki. Przez $R_A,R_B$ oznaczamy sumy kosztów $R$.

Przyrost energii po przenosinach tylko do $y_i$ wynosi co najmniej
$kL\sum_i h_{y_i}-kR_A$. Istotnie, każdy z $2k$ wierszy odległości
wśród tych punktów ma sumę co najmniej $\sum_{A}p_{ij}$ przez trójkąt.
Stąd $\sum_{i<i'}R_{y_i y_{i'}}\le(k-1)\sum_i l_{y_i}+kR_A$.

W kosztach z $f,g$ parujemy $y_2y_3,\ldots,y_{2k-2}y_{2k-1}$.
Na każdej takiej parze stosujemy $R_{fi}+R_{fi'}\le2l_f+R_{ii'}$
i tę samą granicę dla $g$. Poza parami używamy

$$
R_{f,y_{2k}}+R_{fg}\le2l_f+R_{g,y_{2k}},\qquad
R_{g,y_1}+R_{fg}\le2l_g+R_{f,y_1}.
$$

Zatem $\sum_i(R_{f,y_i}+R_{g,y_i})\le2k(l_f+l_g)+2R_B-2R_{fg}$.
Wkład przenosin do $f,g$, wraz z ich kosztem wzajemnym $a^2R_{fg}$,
jest co najmniej

$$
akL(h_f+h_g)-a(k+a)(l_f+l_g)-2aR_B+(2a-a^2)R_{fg}.
$$

Przez $G$ oznaczmy dalszy przyrost energii po przenosinach z $Q$.
Łączny przyrost jest co najwyżej $k^2 LM$ z testu mas. Mnożymy
przez $2/(kL)$ i korzystamy z (1). Współczynniki dostępne do
pokrycia poprawek przy $R_A,R_B$ wynoszą $1-2/L$ oraz $1-4a/(kL)$.
Drugi jest nieujemny i co najmniej $1-2/L$ na krawędziach wewnętrznych
zbioru $B$, bo te występują dopiero przy $k\ge2$.

## 3. Poprawki przy $y_i$

Jak w [016, §2](../016-dziewiec/README.md), do użycia
[014, §4–6](../014-obrecz/README.md) zamykamy listę
$y_1,\ldots,y_{2k}$ punktem $P$ o $l_P=h_P=0$ **tylko do oszacowania
sumy przenosin**. Przyjmujemy $\lambda=1-2/L$ i $\tau=79/50$.
Dla wewnętrznej krawędzi $iv$ bierzemy
$C_{iv}=[l_i+l_v-\lambda R_{iv}/H]_+$,
$p=l_i C_{iv}/(l_i+l_v)$, z zerem dla zerowego mianownika.
Na krawędzi skrajnej bierzemy $p=l_i$ przy jej wewnętrznym końcu.
Każda dodatnia poprawka z $p>0$ powoduje przeniesienie $\tau p$ z $Q$
do odpowiedniego $J$. Pozostała do pokrycia część poprawki jest
$\min(\xi_i,p h_J)$ dzięki (7) z 014. Przy tym użyciu $J\notin F_C$,
bo każdy $J$ jest po stronie przeciwnej do $f,g$.

W (9) z 014 łączna masa na punktach po stronie $P$ poza początkowym
$P$ to teraz $2k+2a$, zamiast $2k+1$. Wyraz $-kt_J$ pozostaje bez zmian,
ponieważ odejmujemy taką samą masę z $P$. Oszacowanie $K_{iJ}\le h_J$
dla obu końców daje w pierwszym współczynniku dodatkowy koszt $zh_J$.
Reszta dowodu (8)–(10) z 014 pozostaje bez zmian. Dla jasności podajemy
dokładny test po podzieleniu przez $k$.

Niech $P_*,T_*$ będą największym kosztem jednej krawędzi i trójkąta
z (11) w 014. Bierzemy $y=1/k$, $\rho,\theta$ jak w §5 poniżej oraz

$$
\begin{aligned}
v&=\tau[2(1-y)P_*+yT_*],& w&=\tau y(p+u),\\
d&=1-y+(v+w)/2,& A'&=L-2-zy-(v+w)/2-\theta d,\\
B'&=y+(v-w)/2 .
\end{aligned}
$$

Tu $v,w$ ograniczają sumę wszystkich przenosin i sumę przy jednym $y_i$
po podzieleniu przez $k$. Należy sprawdzić

$$
v\le L,\quad 2\tau u\le2,\quad A',B'\ge0,\quad
2\tau u d\le L\rho,\qquad \tau(A'+p B')\ge L/2. \tag{2}
$$

Przed wstawieniem górnych granic $B'\ge0$, bo suma wszystkich przenosin
obejmuje przenosiny przy danym $y_i$. Przy zastępowaniu rzeczywistych
sum przez ich górne granice wyrażenie
$A'+pB'$ maleje, bo $p<1$. Po podstawieniu jest ono wklęsłe w $p$.
Wystarczą $p=0,u$. Rachunek w §5 potwierdza (2). Zatem $2G/(kL)$
wraz ze stratami przy $J$ pokrywa wszystkie te poprawki.

Po zsumowaniu (1) na ścieżce zostaje najwyżej $2kM$ oraz

$$
\sum_{i=f,g}\left[-z h_i+\frac{\Gamma}{L}l_i+\xi_i^0\right]
-\frac{2(2a-a^2)}{kL}R_{fg},\qquad \Gamma=2a(1+a/k), \tag{3}
$$

przed odjęciem strat przy $F_C$. Symbol $\xi_i^0$ oznacza poprawkę
przy końcu ścieżki na skrajnym siedmiokącie.

## 4. Pozostałe siedmiokąty

Przyjmijmy $b=11/10$. Na każdym z $j$ zewnętrznych cykli z krawędzią
jednobarwną $cd$ używamy osobnego testu (8) z [016, §3](../016-dziewiec/README.md).
Nazwy $P,Q$ są lokalne. Masy $L+1,L$ dajemy na bliższym i dalszym
końcu średnicy dla $c,d$. Przenosimy po 1 z $P$ do $c,d$ oraz po $r$
z odpowiednich bliższych końców do $f,g$, niezależnie od $F_C$.

Gdy potrzebujemy pomocy przy $c,d$, wybieramy sąsiada $J$ z dodatnią
poprawką $\xi$ według reguły poniżej. Przenosimy z $Q$ do $J$ masę $b$
przy $J\notin F_C$, a przy $J\in F_C$ masę $b_1$, gdzie

$$
b_1=7/10\text{ dla }k\le3,\ j\le2,\qquad b_1=4/5\text{ w pozostałych przypadkach}.
$$

Oznaczmy wybraną masę przez $b'$. Poza kosztem $rb'R_{fg}$ uzyskamy
co najmniej

$$
b'(L-1-2r-b')h_J-b'(2r+b')t_J+b'\xi
+\mathbf1_{J\in F_C}r(l_J+\xi). \tag{4}
$$

Istotnie, we wzorach (8)–(9) z 016 zachowujemy dodatnie $b'\xi$
z $K_{iJ}=-\xi-t_J$ dla właściwego $i=c$ lub $d$.
Gdy $J\in F_C$, ta sama równość zwraca także $r(l_J+\xi)$
w rozliczeniu wcześniejszej przenosiny do jednego z $f,g$.
Koszty dwóch przenosin do jednego punktu są uwzględnione przez $R_{JJ}=2l_J$.

**Wspólny zapas.** Sumujemy testy jak w 016 i mnożymy (3) przez $L$.
Przy każdym końcu $i=f,g$ używamy straty $t_i-H l_i$ na jego przypisanym
cyklu oraz $\xi_i^0\le H l_i$. Współczynnik $L(1-z)$ przy $h_i$ znika
dzięki $jr=1-z$. Łączny koszt $R_{fg}$ w zewnętrznych testach wynosi
co najwyżej $(1-z)(r+b)R_{fg}$. Po uwzględnieniu (3) nadwyżkę pokrywamy
przez $R_{fg}\le l_f+l_g$. Zostaje co najmniej
$S l_i+(1-z)t_i$ dla każdego z końców, gdzie

$$
S=L(1-2H)-\Gamma-(1-z)(2+r)
-\left[(1-z)(r+b)-2(2a-a^2)/k\right]_+\ge0. \tag{5}
$$

Jeśli $j=0$, rachunek jest już zakończony. Jeśli $j>0$, użyjemy zapasu
danego końca tylko w razie $J\in F_C$ na jego jedynym przypisanym cyklu.

**Dostępna pomoc.** Dla $J\notin F_C$ mamy dodatkową stratę $b_J$.
Ponieważ $b(2r+b)\le L(1-H)$, z $b_J\ge\max(0,(1-H)t_J-Hh_J)$
wraz z (4) mamy co najmniej $A_0 h_J+b\xi$. Gdy $J\in F_C$,
dodajemy do (4) zapas (5) i otrzymujemy co najmniej
$A_1 h_J+(b_1+r)\xi$. W tych granicach

$$
\begin{aligned}
A_0&=b(L-1-2r-b)-b(2r+b)H/(1-H),\\
A_1&=b_1(L-1-2r-b_1)+S+r,\qquad
S+1-z+r\ge b_1(2r+b_1).
\end{aligned} \tag{6}
$$

Ostatnia nierówność pokrywa składnik przy $t_J$.

**Wybór sąsiada.** Do pokrycia $L(\xi_c+\xi_d)$ mamy oprócz (6) składnik
$L\lambda_0 R_{cd}$, gdzie $\lambda_0=1-(1+2r)/L$.
Uporządkujmy końce tak, by $m_c\ge m_d$, i weźmy
$q=\min(1/2,H/2+H/\lambda_0)$. Gdy $m_c\le q$, wybieramy spośród
dodatnich poprawek sąsiada z największym $h_J$. Jak w 015, (4), wystarcza

$$
\min(A_0,A_1)\ge L U,\qquad
U=\max_{v,w\in\{0,H/2,q\}}
\left[v+w+v'+w'-2\lambda_0(vw-v'w')/H\right]_+ , \tag{7}
$$

gdzie $v'=\min(v,H/2)$ i analogicznie dla $w'$.
Gdy $m_c>q$, to $\lambda_0 R_{cd}\ge\lambda_0(2m_c-H)m_d
\ge2H m_d\ge\xi_d$. Jeżeli $\xi_c=0$, to nie potrzeba wyboru $J$.
Gdy $\xi_c>0$, wybieramy sąsiada przy $c$ i korzystamy
z $\xi_c\le u h_J$. Wystarczy

$$
A_0\ge (L-b)u,\qquad A_1\ge(L-b_1-r)u. \tag{8}
$$

Gdy wszystkie potrzebne poprawki są zerowe, pomijamy przeniesienie do $J$.
Wynika stąd $\sum_C e_C\le(2k+j)M=(t-1)M$, wbrew (1) z 014.

## 5. Dokładne sprawdzenie zakresów

[Program](sprawdz.py) używa wyłącznie ułamków. Każdy z 1053 zestawów
granic dotyczy całego wskazanego zakresu.

* Dla $k=1,2,3$ bierzemy osobno $0\le j<300$. Dla $j\ge300$ mamy stałe
  $z,b_1$. Używamy $5\le L\le5+6/(2k+300)$ i $0\le r\le(1-z)/300$.
* Przy $k\ge4$ mamy $z=1$, $r=0$, $5\le L\le5.75$. Dzielimy zakres $L$
  na 75 przedziałów długości $.01$. W (2) po obu podstawieniach $p$
  wystarczą $y=0,1/4$ z liniowości. W (5)–(8) funkcja $S$ jest wklęsła
  w $y$ jako funkcja afiniczna minus maksimum dwóch funkcji afinicznych.
  Stąd wystarczą te same końce.

Na prawym końcu przedziału $L$ bierzemy ograniczenie z (2) w 014 dla
$x=5$, parametru 3. Mamy $s^2\le(1/12-3/[2L(L+1)])/2$. Jeśli prawa strona
nie przekracza $1/36$, to z parametru $1/(2s)$ otrzymujemy mocniejsze
$s\le(1+\sqrt{1-30/[L(L+1)]})/10$ jak w 014. Zaokrąglamy $H=s/(1-s)$
z góry do wielokrotności $10^{-5}$ przez porównywanie kwadratów.
Tego samego $H$ używamy w całym przedziale. W (2) bierzemy $\rho,\theta$
z §5 w 014, wybierając wariant według lewego końca przedziału.

Pozostałe testy wykorzystują lewy koniec $L$ i górną granicę $r$,
z wyjątkiem dodatnich zwrotów $+r$ w (6), (8), gdzie stosujemy dolną.
Przy ustalonym $H$ wzrost $L$ podnosi współczynniki przy poprawkach,
zmniejsza koszty narożne i nie zmniejsza $S$. W (7) przedział $[0,q]$
można tylko zmniejszyć. Ponieważ $b\ge b_1\ge\max(U,u)$, dodatni przyrost
lewych stron (7), (8) pokrywa przyrost prawych. Najmniejszy zapas
w ścisłych testach programu przekracza $.022$.
