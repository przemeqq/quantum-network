# 049 · H47 dla dowolnego pakowania niezgodnych podrodzin siedmiokątów

Ustalmy rozkład grafu prostego na $t\ge1$ rozłącznych krawędziowo cykli
długości siedem. Podrodzina jest zgodna, gdy ma wspólne kolorowanie A, B, S
z jednym S na każdym cyklu i naprzemienną ścieżką po usunięciu S.
Niech $\alpha_I\ge0$ będą wagami niezgodnych podrodzin,
$\sum_{I\ni C}\alpha_I\le1$ dla każdego cyklu $C$, a $\nu=\sum_I\alpha_I$.

**Twierdzenie.** Dla pełnej relaksacji z [045](../045-wzor/README.md)
$$
\boxed{\displaystyle
\kappa_{\rm P}\le 6t+\frac{(t-\nu)^2}{4(5t+\nu)}.}
$$
Granica jest osiągalna przy każdym całkowitym $0\le \nu\le t/2$.
Wystarczy konstrukcja z par i dodatkowych cykli jak w
[047](../047-wiele-nieparzyste/README.md).

Poniższy dowód używa jednego parametru dla całego pakowania.
Dopuszczamy, że podrodzina złożona z niewielu cykli straci mniej
od wspólnego progu $M$. Każdej większej podrodzinie stawiamy
odpowiednio silniejsze wymaganie. Kluczowa jest jedna wielkość $\Pi$
mierzona na wszystkich wierzchołkach. Rachunki na ułamkach wykonuje
[sprawdz.py](sprawdz.py).

## 1. Sprowadzenie do pojedynczej przeszkody

Dla $\nu=0$ wystarczy granica pojedynczego cyklu. Załóżmy $\nu>0$
i przypuśćmy, że na dopuszczalnej pseudometryce suma obwodów przekracza
granicę z twierdzenia. Wybierzmy dowolną średnicę $D=d(P,Q)>0$,
piszmy $s=\sqrt{1-D}$, $p=d/D$ oraz
$$
T=t/\nu\ge2,\qquad L=5+6/(T-1)\in(5,11],\quad
M=\frac{(L+1)s^2+1/(4L)}D,\quad
e_C=Y_C/D-6,\quad d_C=M-e_C.
$$
Jak w [047, §1](../047-wiele-nieparzyste/README.md), z [004, (1)](../004-rownosc/README.md)
mamy $d_C\ge0$, $\sum_C d_C<\nu M$ oraz dla $y\ge3$
$$
\frac{3}{2L(L+1)}<\frac1{4y}-(5-y)s^2.
$$
Przy $y=3$ dostajemy $s^2<1/24-3/(4L(L+1))$. Jeśli ta granica jest
co najwyżej $1/36$, możemy wziąć $y=1/(2s)$ i otrzymać
$s\le (1+\sqrt{1-30/(L(L+1))})/10$. Przy $s=0$ druga granica jest
oczywista.

Barwą wierzchołka jest bliższy koniec średnicy, przy remisie zawsze
ten sam. Piszemy $l_i\le w_i$ na odległości do $P,Q$ w skali $p$,
$h_i=l_i+w_i-1$, $t_i=l_i-h_i$. Definiujemy
$$
\Pi=\rho\max_i[h_i-.35l_i]_+,\qquad
\rho=\begin{cases}
.25&5<L<6,\\
.30&6\le L<6.9,\\
.26&6.9\le L<7.2,\\
.22&7.2\le L<8,\\
0&8\le L\le11 .
\end{cases}
$$
Wystarczy wykazać
$$
d_C\ge\Pi,\qquad
\sum_{C\in I}(d_C-\Pi)\ge M-T\Pi
\quad\text{dla każdej niezgodnej podrodziny }I. \tag{1}
$$
Wówczas $\sum_C d_C\ge t\Pi+\nu(M-T\Pi)=\nu M$.

Z testu mas $L,L,1$ na $P,Q,i$ mamy $h_i\le M$, więc $0\le\Pi\le M$.
Jeżeli $e_C\le0$, cykl sam wnosi $d_C-\Pi\ge M-\Pi$ i wystarcza do
drugiej części (1), gdy już znamy pierwszą. Dla $s^2\le1/32$ każdy
cykl z $e_C>0$ ma dokładnie jedną krawędź jednobarwną
z [014, §1](../014-obrecz/README.md). Gdy $s^2>1/32$, mamy $L>8$,
$\Pi=0$ i $s^2<38/1056$. Rachunek w 014 daje $e_C<.007$ w przypadku
co najmniej trzech takich krawędzi. Każdy drugi cykl ma wtedy
$d_{C'}\ge (L-3)(s^2-1/(12L))/D>.007$ z testu dla $y=3$.
To również daje (1), bo niezgodna podrodzina ma co najmniej dwa cykle.

Dalej rozważamy cykle o jednej krawędzi jednobarwnej. Po sprawdzeniu
pierwszej części (1) możemy ograniczyć drugą do dowolnego podzbioru
$m$ cykli z $I$, który daje przeszkodę. Potrzebna nierówność to
$$
\sum e_C\le(m-1)M+(T-m)\Pi. \tag{2}
$$
Jak w 014, w grafie krawędzi jednobarwnych istnieje nieparzysta obręcz
lub prosta nieparzysta ścieżka między dwoma punktami zablokowanymi.
Blokada oznacza wystąpienie poza końcami krawędzi jednobarwnej na pewnym
cyklu z $I$. W przeciwnym razie w każdej składowej można wybrać jako S
całą stronę bez blokad, co dałoby zgodność. Do (2) bierzemy cykle
odpowiadające krawędziom obręczy albo ścieżki, a przy ścieżce także
po jednym cyklu blokującym każdy koniec. Każdy cykl liczymy raz.

## 2. Nierówności lokalne

W każdym zakresie przyjmujemy górne granice $H\ge s/(1-s)$,
$E\ge4s^2$ z §8, $u=(1+H)/2$, $v=2u^2$. Korzystamy z
[014](../014-obrecz/README.md), [017, §1–2](../017-siedem-krotka/README.md)
i [047, §2–3](../047-wiele-nieparzyste/README.md). Mamy
$0\le h_i\le\min(l_i,2s\sqrt{l_i},H)$, $l_i\le u$.
Dla tej samej barwy i różnych barw odpowiednio
$$
R_{ij}=l_i+l_j-p_{ij}\ge l_j t_i+l_i t_j,\quad p_{ij}\le v,\qquad
K_{ij}=w_i+w_j-1-p_{ij}\le\min(h_i,h_j,l_i l_j).
$$
Ostatni iloczyn wynika z Ptolemeusza $p_{ij}\ge w_i w_j-l_i l_j$.
Przy różnych barwach $p_{ij}-w_i\le l_i h_j$.
Dla $z_i=h_i/l_i$ (zero przy $l_i=0$) mamy
$$
\xi_{ij}=[p_{ij}-w_i]_+\le\min(t_i,\eta_i l_i),\quad
\eta_i=\begin{cases}E&z_i\ge.34,\\ H&z_i<.34.\end{cases}
$$
Istotnie, przy $l_i\le1/3$ wystarcza $E$ z 017. Przy $l_i>1/3$
w 017 uzyskano granicę dla $\xi_{ij}/l_i$ równą
$$
\frac{9s^2/(1-s^2)+(1-3z_i)l_i}{2+l_i}. \tag{3}
$$
Dla $z_i\ge.34$ jest ona co najwyżej $E$ według sprawdzianu.
Dla mniejszych $z_i$ także możemy zacieśnić $H$, biorąc maksimum
$E$ i (3) na obu końcach $[1/3,u]$ oraz minimum wyniku z $H$.

Po usunięciu jednobarwnej krawędzi $cd$ z cyklu $C$ pozostaje ścieżka
naprzemienna. Piszemy $X=l_c$, $Y=l_d$, $R=R_{cd}$.
Na skrajnych krawędziach ścieżki mamy poprawki $\xi_c,\xi_d$
przy sąsiadach $J_c,J_d$ końców $c,d$. Zachodzi
$$
e_C\le h_c+h_d-R+\xi_c+\xi_d-\mathcal B, \tag{4}
$$
gdzie $\mathcal B$ jest sumą wybranych strat $1-p_{ij}$ na pozostałych
czterech krawędziach. Można zachować też poprawkę ze znakiem
$p_{cJ}-w_c$, wtedy $K_{cJ}=-t_J-(p_{cJ}-w_c)$.
Strata przy $i$ wynosi co najmniej $[1-z_i-\eta_i]_+l_i$.
Dla straty $b_J$ na następnej krawędzi po poprawce przy $c$ mamy
$$
\begin{aligned}
\xi_c-b_J&\le e_c^0 l_c,\quad e_i^0=\min(1-z_i,\eta_i,E/(1-H)),\\
Lb_J-A l_J&\ge -A h_J/(1-E)
\quad(0\le A\le B_*),\\
B_*&=L\min\left(1-E,\frac{1-H-.34}{1-.34/(1-E)}\right).
\end{aligned} \tag{5}
$$
Pierwsza linia to 017, §2. Druga dla $z_J\ge.34$ wynika z
$b_J\ge[(1-E)l_J-h_J]_+$, a poniżej $.34$ z
$b_J\ge(1-H-z_J)l_J$ i sprawdzenia obu końców przedziału.
Jeśli $\xi_c>b_J$, to $1-H-z_J<u z_J$, zatem $z_J>.34$.
Stąd $z_J>(1-E)/(1+u)$ i
$$
l_J\le W=\min\{u,(1+u)H/(1-E), E((1+u)/(1-E))^2\}. \tag{6}
$$

Dla $X,Y\le q$, $q\ge H$, $0\le\lambda\le1$ kładziemy
$$
Z(q,\lambda)=\max\{q,2H,q+H-\lambda(q-H),2q-2\lambda q(q-H)/H\}.
$$
Mamy $C_{cd}=[X+Y-\lambda R/H]_+\le Z(q,\lambda)$ przez podstawienie
$R\ge Y[X-H]_++X[Y-H]_+$ i sprawdzenie $X,Y\in\{0,H,q\}$.
Przy $p_c=XC_{cd}/(X+Y)$, $p_d=YC_{cd}/(X+Y)$, z zerem dla
zerowego mianownika, otrzymujemy
$$
\xi_c+\xi_d\le\lambda R+\sum_{i=c,d}\min(\xi_i,p_i h_{J_i}). \tag{7}
$$
W szczególności wystarcza $\lambda R+Z(q,\lambda)h_J$, gdy wybierzemy
największe $h_J$ wśród dodatnich poprawek. Gdy ich brak, pomijamy
przeniesienie do $J$. Jeżeli $\lambda(q-H)\ge H$, to $Z=q$.
Dla $X\ge H$ mamy też
$$
R\ge Y(X-H)+X\xi_d\ge\left(X+\frac{X-H}{H}\right)\xi_d. \tag{8}
$$

## 3. Testy mas i pojedynczy cykl

Dla każdej próby używamy osobnego wektora mas. Przy zbieżnościach
punktów dodajemy masy wystąpień. Zaczynamy od mas $L+1,L$ na $P,Q$.
Energia $\sum_{i<j}m_i m_j p_{ij}$ może wzrosnąć o $LM$.
Przeniesienie masy $r$ z bliższego końca do $i$ daje
$r(Lh_i+l_i)-r^2l_i$ po stronie $P$, a $r(Lh_i-t_i)-r^2l_i$
po stronie $Q$. Koszt wzajemny przenosin do $i,j$ to iloczyn mas
razy $R_{ij}$ lub $K_{ij}$ według barw.

Niech $P$ będzie lokalnie bliższym końcem dla $c,d$.
Po przeniesieniu po 1 do $c,d$ energia wzrasta o $L(h_c+h_d)-R$.
Do $J=J_c$ z dodatnią poprawką $\xi$ można teraz przenieść $b$ z $Q$.
Wkład przed kosztami z dalszymi punktami wynosi
$$
b(Lh_J+\xi-K_{dJ})-b^2l_J. \tag{9}
$$
Działa też wzór po zamianie $c,d$.

Aby wykazać $d_C\ge\Pi$, przenosimy dodatkowo $\rho$ do punktu $x$
realizującego dodatnie maksimum w $\Pi$. Przy $\Pi=0$ wystarcza 004.
Dla strony $P$ trójkąt $R_{cx}+R_{dx}\le2l_x+R$ daje przyrost
co najmniej $\rho[Lh_x-(1+\rho)l_x-R]$.
Dla strony $Q$ mamy $K_{cx}+K_{dx}\le(v+R)l_x$ i przyrost co najmniej
$\rho[(L+1)h_x-(1+v+\rho)l_x-R]$. Oba dają $L\Pi-\rho R$ według §8.

Wobec (4) pozostaje opłacić poprawki, mając $L\lambda R$
dla $\lambda=1-(1+\rho)/L$. Przy
$q=H(1+1/\lambda)$ i $X,Y\le q$ używamy (7) z $Z=q$.
W przeciwnym razie przyjmujemy $X\ge Y$, $X>q$.
Wtedy $\lambda R\ge\xi_d$ i wystarcza poprawka przy $c$.
Dla potrzebnej poprawki przenosimy do $J$ masę 1. Z (9), (5)
i kosztu z $x$ co najwyżej $2\rho l_J$ dostajemy
$$
\left(L-\frac{1+u+2\rho}{1-E}\right)h_J+\xi
\ge \max(Lq,(L-1)u)h_J+\xi.
$$
To wystarcza w obu przypadkach i dowodzi pierwszej części (1).

## 4. Ścieżka długości jeden

Niech $fg$ będzie jednobarwną krawędzią cyklu $B$ z oboma końcami
zablokowanymi. Dla każdego z $m-1$ przypisanych cykli $C$ zbiór
przypisanych punktów oznaczamy przez $F$. Dla $m=2$ jest to para,
dla $m=3$ pojedynczy punkt. Niech $R_F=R_{fg}$ dla pary, zero dla
jednego punktu. Z (4)–(5) na $B$ mamy
$$
e_B\le\sum_{i=f,g}(h_i+e_i^0 l_i)-R_{fg}.
$$
Przy $m\le3$ zachodzi $(T-m)\Pi\ge0$. Istotnie, gdy $T<3$, mamy
$L>8$ i $\Pi=0$. Na każdy koniec możemy więc
przeznaczyć $(T-m)\Pi/2$. Aby wykazać (2), wystarczy pokryć na każdym
$C$ sumę $L(h_i+e_i^0 l_i)$ dla $i\in F$ za pomocą
$L(M-e_C)+LR_F$ i tych przydziałów pomnożonych przez $L$.
W §5 część składnika $e_i^0 l_i$ pokryjemy bezpośrednio, zachowując
poprawkę i stratę z $B$.

W teście z §3 po przeniesieniu po 1 do $c,d$ pokrywamy więc także
$L(\xi_c+\xi_d)$, dysponując $(L-1)R$ z (4).
Wprowadźmy dla punktu $i$ o $z=z_i$ funkcję
$$
\begin{aligned}
V_i(r)={}&L\left[
1-e_i-(1-\beta_i)e_i^0-2z+(\gamma-1)(1-z-e_i)
+\rho [T-m]_+[z-.35]_+/2
\right]\\
&+r(Lz-1-r),\qquad e_i=\min(1-z,\eta_i).
\end{aligned} \tag{10}
$$
Tu $\gamma$ oznacza liczbę, ewentualnie ułamkową, przydzielonych
strat na $C$ o wartości co najmniej $(1-z-e_i)l_i$ każda.
Ułamek $\beta_i$ określa część poprawki z $B$ rozliczaną bezpośrednio.
Zwykły wybór to $\beta_i=0$. Masę $r_i$ przenosimy do $i$
z bliższego końca. Po rozliczeniu przydziałów i strat, poza kosztem
wzajemnym $r_f r_g R_F$ w przypadku pary, pozostaje co najmniej
$$
\begin{cases}
V_i(r_i)l_i-r_iR,& i\text{ po stronie }P,\\
V_i(r_i)l_i+r_i(h_i-K_{ci}-K_{di}),& i\text{ po stronie }Q .
\end{cases} \tag{11}
$$
To bezpośrednie rozwinięcie z §3 z użyciem
$R_{ci}+R_{di}\le2l_i+R$. We wszystkich przypadkach sprawdzamy
$r_f r_g\le L$ przy parze.

Po usunięciu z $C$ trzech krawędzi $cd,cJ_c,dJ_d$ pozostaje ścieżka
na pięciu punktach. Pozycje 2 i 4 mają barwę $P$, a pozycje 1, 3 i 5
barwę $Q$. Skrajne pozycje 1 i 5 to $J_c,J_d$.

### Punkty $F$ po stronie $P$

Przy każdym punkcie bierzemy całą stratę na jednej incydentnej krawędzi
i $.4$ drugiej, więc $\gamma=1.4$. Przy obu punktach te pary krawędzi
są rozłączne. Jeśli potrzeba straty na krawędzi przy $J_c$ lub $J_d$,
tam używamy części $.4$ i zostawiamy co najmniej $.6$.

Dobieramy masy $r_i$ z $V_i(r_i)\ge0$ i wspólne granice
$r_i\le r$, $r_i l_i\le G$ według §8. Przy $j=|F|$ bierzemy
$\lambda=1-(1+jr)/L$ oraz (7) z $q=u$. Do wybranego $J$
przenosimy $b=1.4$. Koszt z $F$ wynosi co najwyżej $bjG l_J$.
Z (9), $K_{dJ}\le h_J$ i (5) z $.6$ straty dostajemy co najmniej
$$
b\left(L-1-\frac{b+jG}{1-E}\right)h_J
\ge L Z(u,\lambda)h_J.
$$
Razem z (11) wystarcza to do rozliczenia cyklu.

## 5. Ścieżka długości jeden, punkty $F$ po stronie $Q$

W (10) przydzielamy $\gamma=1$ pozycji skrajnej i $\gamma=2$ środkowej.
To są wszystkie krawędzie przy tych pozycjach na pozostałej ścieżce.
Jeżeli $J_c$ lub $J_d$ nie należy do $F$, jego strata pozostaje dostępna.

### Bezpośrednie rozliczenie części poprawki z $B$

Dla wskazanych poniżej $j$ punktów z $F$ bierzemy
$$
\beta_i=\min(1,G_0/l_i),\qquad
G_0=\frac1j\left(1-\frac{2+A_0}{L(1-E)}\right)
$$
z zerem przy $l_i=0$. Dla tych punktów w (10) zastępujemy $e_i^0$ przez $e_i$,
bo odkładamy całą stratę z $B$ do rozliczenia poniżej.
Oznaczmy przez $N_i$ sąsiada $i$ na $B$ poza krawędzią $fg$.
Używamy $\xi_{iN_i}\le(1-\beta_i)e_i l_i+\beta_i l_i h_{N_i}$.

Wśród wskazanych punktów z dodatnią poprawką wybieramy największe
$h_{N_i}$ i przenosimy 1 z $P$ do tego $N=N_i$.
Ponieważ $R_{cN}+R_{dN}\le2l_N+R$, koszt z przypisanym $i$ ma
$K_{iN}<0$, a koszt z pozostałymi przenosinami ograniczymy przez
$A_0l_N$, wkład wynosi co najmniej $Lh_N-(2+A_0)l_N-R$.
Chcemy odzyskać łącznie $L\sum_i\beta_i l_i h_N\le LjG_0h_N$.
Na pokrycie $R$ zużywamy jedną jednostkę z $L-1$.

Z (5) przy $N$ odzyskujemy wymaganą kwotę, bo $2+A_0\le B_*$.
Gdy brak dodatniej poprawki, pomijamy to przeniesienie.
Dalej mamy do dyspozycji $(L-2)R$.
W obliczeniach można zmniejszyć $G_0$ albo wziąć górną granicę na
$l_i$ w mianowniku $\beta_i$.

### Oba punkty na skrajach

Wtedy $m=2$, $j=2$, $A_0=.78$. Każdy punkt spełni $r_i l_i\le.78$,
więc $K_{iN}\le l_i l_N$ daje zapowiedzianą granicę na pozostały koszt.
Niech $X\ge Y$ po zamianie końców w razie potrzeby.
W (11) dla $i=J_c$ zachowujemy dokładne
$K_{ci}=-t_i-(p_{ci}-w_c)$. Po pokryciu poprawki ze znakiem w (4)
wkład wynosi co najmniej
$$
[V_i(r_i)+r_i(1-Y)-(L-r_i)X z_i]l_i. \tag{12}
$$
Korzystamy z $K_{di}\le Yl_i$. Drugi punkt ma taką samą granicę
z zamianą $X,Y$. Ponieważ $Y\le v-X+R$, w pierwszej granicy możemy
użyć $Y\le\min(u,v-X)$ kosztem $.78R$, a w drugiej
$Y\le\min(X,v-X)$ kosztem $LH R$. Wystarcza $L-2\ge .78+LH$.
Przy tych podstawieniach sprawdzian znajduje dla obu punktów masy
z nieujemnym nawiasem w (12).

### Jeden punkt skrajny, ewentualnie także środkowy

Niech $i=J_c\in F$, a $J=J_d\notin F$. Przenosiny do $N$ dotyczą
tylko $i$, więc $j=1$, $A_0=1.15$. Ustalamy $0\le b\le1$.
Gdy $\xi=\xi_d>0$, przenosimy $b$ do $J$. Przy każdej pozycji $a\in F$
łączymy koszt z $J$ z częścią kosztu z $d$, korzystając z
$$
K_{da}+R_{aJ}\le l_J+h_a-\xi
$$
z trójkąta $p_{aJ}\ge p_{dJ}-p_{da}$. Dla pozostałej części
$1-b$ używamy $K_{da}\le Y l_a$. Przy $\xi=0$ pomijamy przeniesienie
i wystarcza $K_{da}\le h_a$ dla części $b$.

Wkłady punktów, poza $-b r_a(l_J-\xi)$ przy dodatniej poprawce,
są po podzieleniu przez $l_a$ co najmniej
$$
\begin{aligned}
J_c:\quad &V_a(r_a)+r_a(1-b z_a-(1-b)Y)-(L-r_a)Xz_a,\\
\text{środek}:\quad &V_a(r_a)+r_a((1-b)(z_a-Y)-X). \tag{13}
\end{aligned}
$$
Przy $J_c$ uwzględniliśmy już poprawkę ze znakiem jak w (12).
Przy zerowym $l_a$ wkłady poza wydzielonym kosztem są nieujemne
bez dzielenia. Zastępujemy $Y$ przez $\min(u,v-X)$, czego koszt
wynosi najwyżej $(1-b)G R$ dla $G\ge\sum_{a\in F}r_a l_a$.
Po tym podstawieniu program znajduje masy z nieujemnymi (13).
Sprawdza też $r_{\rm śr}l_{\rm śr}+bu\le A_0$ (zero za brakujący środek),
co ogranicza koszt z $N$.

Niech $r$ ogranicza sumę mas $r_a$ i $C=L-2-(1-b)G\ge0$.
Po wstawieniu (9), (5) i wydzielonych kosztów możemy uzyskać
$$
A h_J+b(1+r)\xi+C R,\qquad
A=b\left(L-\frac{b+X+r}{1-E}\right).
$$
Zwiększenie sumy mas do $r$ pogarsza granicę, bo $\xi\le u h_J$.
Mamy $R\ge(X+[X-H]_+/H)\xi$ z Ptolemeusza i $\xi\le HY$.
Wystarczy sprawdzane
$$
A\ge0,\quad A+u[b(1+r)+C(X+[X-H]_+/H)-L]\ge0.
$$

### Tylko punkt środkowy

Teraz $m=3$, $F=\{i\}$, $j=1$, $A_0=u$. Jedynym dodatkowym
kosztem z $N$ może być przeniesienie masy 1 do sąsiada $J$ na $C$.
Przyjmijmy
$$
q=\frac H{1+H}\left(1+\frac L{L-5/2}\right).
$$
Można użyć większego progu, jak w §8.

Jeżeli $X\ge Y$, $X\ge q$ po uporządkowaniu, bierzemy $J=J_c$.
Wykorzystujemy trójkąt $K_{ci}+R_{iJ}\le l_J+h_i-\xi_c$,
tak jak w (13) z zamianą $c,d$ i $b=1$.
Wystarczy $V_i(r_i)-r_i(v-q)\ge0$, gdyż $Y\le v-q+R$
i rezerwujemy $.5R$ przy $r_i l_i\le.5$.
Z (8) mamy $(L-5/2)R\ge L\xi_d$. Dla $\xi_c>0$ przenosimy 1
do $J$. Z (9), wydzielonego kosztu i (5) pozostaje
$$
\left(L-\frac{1+u+r_i}{1-E}\right)h_J+(1+r_i)\xi_c\ge L\xi_c.
$$

Gdy $X,Y\le q$, przeznaczamy $(L-2)R$ na (7) dla $\lambda=1-2/L$.
Przy dowolnym $J=J_c$ z dodatnią poprawką $\xi$ przenosimy do niego 1.
Przyjmujemy $0\le b\le1$ i dla części $b$ stosujemy powyższy trójkąt,
dla reszty $R_{iJ}\le2l_J$. Z (11) wystarcza
$$
V_i(r_i)+r_i((1-b)(z_i-q)-q)\ge0 .
$$
Działa też przy zamianie końców, a przy braku dodatnich poprawek
pomijamy przeniesienie i stosujemy $K_{ci}\le h_i$ dla części $b$.
Z (9) i (5) uzyskujemy dla wybranego $J$ co najmniej
$$
A h_J+B\xi,\qquad A=L-\frac{1+q+(2-b)r_i}{1-E},\quad B=1+b r_i.
$$
Wybieramy największy taki wynik $D_0$. Każdy składnik sumy w (7)
jest co najwyżej $D_0 p_i/(A+Bp_i)$. Z wklęsłości i monotoniczności
suma ta nie przekracza $D_0 Z/(A+BZ/2)$ dla $Z=Z(q,\lambda)$.
Program sprawdza $A\ge(L-B/2)Z>0$.
W obu wariantach wystarczy sprawdzić ostatnią granicę przy górnym
ograniczeniu $r_i$, bo spadek $A$ przeważa nad wzrostem składnika z $B$.
To zamyka dowód (2) dla ścieżki długości jeden.

## 6. Obręcze i ścieżki o długości $2k+1\ge3$

Przy obręczy bierzemy jej $2k+1$ cykli. Przy ścieżce
$f,y_1,\ldots,y_{2k},g$ bierzemy $2k+1$ cykli ścieżki oraz $j$
różnych zewnętrznych cykli z przydziałem, $0\le j\le2$. Nazwy
$P,Q$ dobieramy tak, by wszystkie punkty obręczy lub ścieżki miały barwę
$P$. Niech $y=1/k$. W jednym teście ze zwykłymi masami $L+1,L$
na $P,Q$ przenosimy z $P$ następujące masy.

* Dla obręczy każdy punkt otrzymuje $y$.
* Dla ścieżki każdy $y_i$ otrzymuje $y$. Końce $i=f,g$ otrzymują
  $a_i y$ z $0\le a_i\le1$, dobieranymi osobno w §7.

Przyrost energii będziemy mnożyć przez $2k$ i porównywać
z $L\sum e_C$ dla $2k+1$ cykli. Test pozwala na przyrost $2kLM$ po
przemnożeniu. Dodatkowo do punktu $x$ realizującego maksimum w $\Pi$
przeniesiemy z jego strony masę
$$
c=\rho\left[1-\frac{y(T-j_*-1)}2\right]_+,\qquad
j_*=\begin{cases}0&\text{obręcz},\\2&\text{ścieżka}.\end{cases}
$$
Przy $\Pi=0$ pomijamy to przeniesienie. Chcemy uzyskać dzięki niemu
przed przemnożeniem $c L(h_x-.35l_x)$ przy dodatniej $\Pi$.
Po przemnożeniu jest to co najmniej $(m-T)L\Pi$, gdyż
$m\le2k+1+j_*$. To dokładnie wystarczy w (2), gdy dla każdego
zewnętrznego cyklu użyjemy $LM$ i rozliczymy pozostałe koszty.

### Wkład podstawowy i punkt $x$

Na obręczy sumę $R$ po jej krawędziach oznaczamy $R_0$.
Z [014, §3](../014-obrecz/README.md) wkład podstawowy po przemnożeniu
wynosi co najmniej
$$
2L\sum_i h_i-(1+y)R_0 .
$$
Istotnie, dzielimy tamte masy przez $k$ i mnożymy zmianę energii
przez $2k$. Dla każdego $w$ tej samej barwy i dla długości punktów
obręczy mamy z trójkąta oraz $p_{ij}\le v$
$$
y\sum_i R_{wi}\le(2+y)l_w+yR_0/2,\qquad
y\sum_i l_i\le v_1+yR_0/2,\quad v_1=(1+y/2)v.
$$
Wystarczy zsumować $R_{wi}+R_{wj}\le2l_w+R_{ij}$
oraz $l_i+l_j\le v+R_{ij}$ po krawędziach.

Na ścieżce oznaczamy przez $R_0$ sumę po dopasowaniu
$y_1y_2,\ldots,y_{2k-1}y_{2k}$, a przez $R_1$ sumę po reszcie.
Wkład podstawowy po przemnożeniu jest co najmniej
$$
2L\sum_{j=1}^{2k}h_{y_j}-2R_0-4yR_1+
\sum_{i=f,g} [2a_i Lh_i-2a_i(1+a_i y)l_i].
$$
Dla punktów wewnętrznych to [018, §2](../018-siedem-dluga/README.md).
Dla różnych mas końców stosujemy z tego samego parowania
$$
\sum_{j=1}^{2k}R_{f,y_j}\le
2k l_f+R_1-R_{fg}.
$$
Łączymy $y_2y_3,\ldots,y_{2k-2}y_{2k-1}$, a na drugim końcu
$R_{f,y_{2k}}+R_{fg}\le2l_f+R_{g,y_{2k}}$.
Składnik $R_{f,y_1}$ jest już częścią $R_1$.
Analogicznie rozliczamy $g$. Po zważeniu przez $a_f,a_g$ współczynnik
kosztu przy $R_1$ jest najwyżej 2 przed czynnikiem $2y$.
Składnik z $R_{fg}$ po uwzględnieniu kosztu wzajemnego ma korzystny
znak, bo $a_f+a_g\ge a_f a_g$. Z dopasowania otrzymujemy też
$$
y\sum_j R_{w,y_j}\le 2l_w+yR_0,\qquad
y\sum_j l_{y_j}\le v_1+yR_0,\quad v_1=v .
$$

Oznaczmy $\sigma=1/2$ dla obręczy i $\sigma=1$ dla ścieżki.
Przyrost z przeniesienia do $x$, przed przemnożeniem, poza kosztami
z końcami $f,g$ w przypadku ścieżki, jest co najmniej
$$
cL(h_x-.35l_x)-c\sigma y R_0 .
$$
Dla strony $P$ korzystamy z powyższych granic na sumy $R$ oraz
$.35L\ge1+c+y$ na obręczy, $.35L\ge1+c$ na ścieżce.
Dla strony $Q$ używamy $K_{ix}\le l_i l_x$, $l_x\le1$,
sum długości oraz $.35(L+1)\ge1+v_1+c$.
Warunki te są potrzebne tylko przy $c>0$.
Koszt z końcem $i=f,g$ wynosi po przemnożeniu najwyżej $2a_i c D_1 l_i$,
gdzie $(D_1,D_2)=(2,u)$ dla $x$ po stronie $P$, a $(u,2)$ dla $Q$.
Wtedy koszt jednostkowego przeniesienia do dowolnego $J$ po stronie $Q$
z punktem $x$ wynosi przed przemnożeniem najwyżej $cD_2 l_J$.

### Poprawki przy punktach wewnętrznych i na obręczy

Wybierzemy górną granicę $a$ sumy dalszych przenosin z $Q$ i kładziemy
$g=aW$, gdzie $W$ pochodzi z (6). Stosujemy
$$
\lambda=
\begin{cases}
1-(1+y+c+g)/L&\text{obręcz},\\
1-(2+2c+2g)/L&\text{ścieżka}.
\end{cases}
$$
W (4) po odjęciu kosztów $R_0$ z wkładu podstawowego i punktu $x$
na każdej krawędzi z $R_0$ zostaje $L\lambda R_{ij}$ oraz
$2\sigma g R_{ij}$ na dalsze przenosiny. Dla $R_1$ wystarcza
$4y\le L$ na krawędziach skrajnych oraz $4y\le2$ na wewnętrznych,
które występują dopiero przy $k\ge2$.

Na każdej krawędzi między punktami wewnętrznymi oraz na obręczy
stosujemy (7). Przy skrajnej krawędzi ścieżki dla jej wewnętrznego
końca $i$ bierzemy $p_i=l_i$. Do opłacenia przy każdym wystąpieniu
zostaje $\min(\xi_i,p_i h_J)-b_J$. Pomijamy niedodatnie składniki.
Pozostali sąsiedzi $J$ spełniają (6). Krawędzie dla strat $b_J$,
dla analogicznych strat przy poprawkach końców $f,g$ oraz dla
przypisanych blokad w tych cyklach można wybrać jako różne jak
w 018, §1. Sąsiedzi mają barwę przeciwną do blokad.
Po odrzuceniu skrajnych krawędzi kierujemy ścieżkę na pięciu punktach
ku jednemu z punktów bez przydziału. Co najwyżej cztery punkty
potrzebują krawędzi wychodzących.

Współczynniki $p_i$ liczymy po wystąpieniach. Mamy
$$
0\le p_i\le u,\qquad
y\sum p_i\le P_0=2u+2y[2H-\lambda(u-H)]_+ .
$$
Dla ścieżki zamykamy listę wewnętrzną przez $P$ tylko do tej granicy.
Dowód jak w [014, §6](../014-obrecz/README.md) stosujemy w zmiennych
$l_i\in\{0,H,u\}$ z $R_{ij}\ge l_j[l_i-H]_++l_i[l_j-H]_+$.
Maksimum sumy $C_{ij}$ wypada w tych punktach z odcinkowej wypukłości.
Przy $\lambda(u-H)\ge H$ każda krawędź daje co najwyżej $u$,
a para $u,u$ daje zero. Bez pary $u,u$ musi być nieparzysta liczba
krawędzi z obiema etykietami w $\{0,H\}$. Jeśli takich krawędzi jest
co najmniej trzy, suma jest najwyżej $(2k-2)u+6H$, bo każda z nich
kosztuje najwyżej $2H\le u$ przy $H\le0{,}24$. Ponieważ $\lambda\le1$,
$$
6H-2u=4H-2(u-H)\le 2[2H-\lambda(u-H)]_+ .
$$
Po przemnożeniu przez $y=1/k$ otrzymujemy żądaną granicę.
Przy jednej takiej krawędzi razem z dwiema
sąsiednimi wynik jest co najwyżej
$2u+2[2H-\lambda(u-H)]_+$, co widać dla par $0,0$,
$0,H$ i $H,H$.

Kładziemy
$$
B=a/2,\quad N=1+v_1+B+D_2c,\quad A=L+1-B-N/(1-E),\qquad
r_J=\frac{L p_i}{2(A+B p_i)} .
$$
Przenosimy z $Q$ do $J$ masę $y r_J$. Według §8
$$
A>0,\quad r_{\max}=\frac{Lu}{2(A+Bu)}\le1,\quad
2r_{\max}N\le B_*,\quad
y\sum_J r_J\le\frac{L P_0}{2(A+B P_0/(4+2y))}\le a.
$$
Przedostatnia nierówność wynika z wklęsłości funkcji definiującej
$r_J$ i co najwyżej $4k+2$ wystąpień.

Sprawdźmy zmianę energii przed przemnożeniem. Piszmy $b_J'=yr_J$
i $a'=\sum b_J'\le a$. Koszt wzajemny dalszych przenosin jest równy
$\frac12\sum_{J,Z}b_J'b_Z'R_{JZ}$ z przekątną.
Z [014, (8)](../014-obrecz/README.md) dla wystąpienia $J$ przy $i$ mamy
$$
R_{JZ}\le l_J+h_Z-\xi_i-K_{iZ}.
$$
Po wstawieniu tej granicy współczynnik przy koszcie $K_{iZ}$
z pierwotnej masy $y$ w $i$ zmniejsza się o połowę sumy przenosin
przy $i$. Jest nadal nieujemny, bo są najwyżej dwa wystąpienia
i $r_{\max}\le1$. Możemy więc użyć $K_{iZ}\le l_i l_Z$
oraz granic na sumy $l_i$ z pierwszej części §6.

Łącznie, poza kosztami przy $R_0$ i końcach, dostajemy za każdą
jednostkę przenoszoną do $J$ co najmniej
$$
(L+1)h_J-(1+v_1+D_2 c)l_J-\frac{a'}2(l_J+h_J-\xi_i)
\ge (L+1-B)h_J-Nl_J+B\xi_i.
$$
Użyliśmy $\xi_i\le h_J$. Koszt przy $R_0$ wynosi przed przemnożeniem
najwyżej $\sigma y R_0\sum b_J'l_J\le\sigma y R_0 g$.
Po przemnożeniu jest pokryty pozostawioną kwotą.
Koszt przy $i=f,g$ jest po przemnożeniu najwyżej $2a_i g l_i$.
Teraz z (5) po przemnożeniu i dodaniu $L b_J$ uzyskujemy
$$
2r_J(A h_J+B\xi_i)\ge L\min(\xi_i,p_i h_J).
$$
To kończy rozliczenie obręczy. Dla ścieżki zostają oba końce.

## 7. Końce długiej ścieżki

Niech $C_0=g+D_1c$. Dla każdego $i=f,g$ używamy (5) przy jego
skrajnej krawędzi oraz jednej straty co najmniej $(1-\eta_i-z_i)l_i$
w przypisanym cyklu. Z wkładu podstawowego i kosztów z §6 pozostaje
$V l_i$, gdzie
$$
V=L(1-\eta_i-e_i^0+(2a_i-2)z_i)
-2a_i(1+C_0+y a_i).
$$
Sprawdzimy $V\ge0$. Przy przypisaniu wewnętrznym to wystarczy.

Na każdym cyklu zewnętrznym używamy testu z §3 bez punktu $x$.
Kładziemy $\lambda=1-1/L$ oraz $q=H(1+1/\lambda)$.
Gdy $X,Y\le q$ wybieramy największe $h_J$ wśród dodatnich poprawek
i po (7) wystarcza $Lq h_J$. W przeciwnym przypadku po uporządkowaniu
$X\ge Y$ mamy $\lambda R\ge\xi_d$ i wystarcza $L\xi_c$ przy $J_c$.
Gdy wybrany $J$ nie jest przypisaną blokadą, (9) z masą 1
i jego dodatkowa strata z (5) dają co najmniej
$(L-1-1/(1-E))h_J\ge Lu h_J$.
Przydziały krawędzi robimy jak w §6.

Jeśli wybrany $J$ jest przypisanym końcem $i$, jego stratę już zużyliśmy.
Przenosimy do niego $0\le b\le1$. Ze wzoru (9) i $K_{dJ}\le h_J$
wystarczy, aby
$$
V\ge0,\quad
V+b(L-1)z_i-b^2\ge\max\{Lq,(L-b)u\}z_i.
$$
W pierwszym przypadku pomijamy dodatni składnik $b\xi$, w drugim
korzystamy z niego przy $\xi\le u h_J$. Każdy koniec może użyć swojej
rezerwy tylko w jednym cyklu. Także gdy obie blokady są w tym samym
cyklu, wybieramy tylko jedno wystąpienie $J$. To kończy dowód (2).

## 8. Zakres weryfikacji

Uruchom **python -B paper/v4.0/data/049-wiele-siedem/sprawdz.py**.
Program używa ułamków i liczb całkowitych. Sprawdza wystarczające
nierówności skalarne użyte powyżej. Nie przeszukuje grafów.

### Parametry wspólne

Dzielimy $5\le L\le11$ na 600 przedziałów $[L_0,L_1]$ długości $.01$.
W punkcie zmiany $\rho$ używamy przedziału po prawej.
Funkcja **param** bierze górną granicę na $s$ z §1 przy $L_1$.
Pierwiastki, $H$ i $E$ zaokrągla w górę do wielokrotności $10^{-6}$.
Stosujemy $L_0$ przy dodatnich wkładach i $L_1$ przy kosztach,
a za dolną granicę $T$ bierzemy $1+6/(L_1-5)$. Sprawdzamy
$H\le.24$, $E<H$, oszacowanie (3) dla $z_i\ge.34$ oraz
dolną granicę na $B_*$ z (5).

### Funkcja short

Dzielimy $z_i\in[0,1]$ co $.05$ oraz w $.34,.35,1-H,1-E,1-E/(1-H)$.
Dla $z_i\in[z_0,z_1]$ bierzemy
$$
l_i\le W_i=\min\{u,1/(2-z_1),H/z_0,E/z_0^2\}
$$
z pominięciem wyrażeń o zerowym mianowniku.
Do $\beta_i$ wstawiamy $W_i$. Używamy tej samej masy $r_i$
dla całego przedziału $z_i$. Sprawdzane wyrażenia są na nim
afiniczne w $z_i$ przy ustalonych pozostałych parametrach. Ich minimum
po obu końcach przedziału $L$ jest wklęsłe w $z_i$, więc wystarczą
oba końce przedziału $z_i$. Rozstrzygnięcie dla $.34$ z lewej używa
słabszej granicy $\eta_i=H$.

Każdy z dwóch warunków ma postać $p+qr_i-r_i^2\ge0$.
Dla $D_*=10^6$ sprowadzamy go do postaci
$P D_*+Qh-h^2\ge0$, gdzie $h=D_*r_i$ jest całkowite, a $P,Q$
są dolnymi ograniczeniami $D_*p,D_*q$. Funkcja **minimum**
wybiera wspólne $h$ i sprawdza obie nierówności przez bezpośrednie
podstawienie. Dla (12)–(13) używamy górnego zaokrąglenia $X$.
W dodatnim iloczynie $Xz_i$ ewentualny nadmiar po przeskalowaniu
jest mniejszy niż 1, więc w **trial** odejmujemy jeszcze 2.
Nieudana próba zwraca masę 100, która nie przejdzie kontroli zasobów.
Po wszystkich przedziałach $z_i$ bierzemy osobno maksimum $r_i$
i maksimum $r_i W_i$.

* Dla strony $P$ sprawdzamy §4 z ustalonym $b=1.4$.
* Dla obu pozycji skrajnych oraz jednej skrajnej w §5 dzielimy
  $X\in[0,u]$ na połowy do spełnienia warunków. Na odcinku $[s,t']$
  używamy $X\le t'$ oraz $Y\le\min(u,v-s)+R$. W drugim nawiasie
  (12) przy obu pozycjach skrajnych używamy $Y\le\min(t',v-s)+R$.
  W granicy na $R$ wynikającej z (8) używamy $X\ge s$.
  W (13) wystarczają próby $b$ co $.05$.
* Dla jednej pozycji środkowej próg to
  $q=H(1+L_1/(L_0-5/2))/(1+H)$. W drugim wariancie sprawdzamy
  kolejne $b$ od 1 do $.70$ co $.02$.

Przy każdej dodatkowej przenosinie do sąsiada sprawdzamy
dopuszczalność (5). Kontrolujemy też sumę przenoszonych mas
i koszt przy $R_F$. Przy obu pozycjach skrajnych czynnik przy $R$
zużyty w drugiej granicy (12) to co najwyżej $L_1H$.

### Funkcja long

Najpierw sprawdzamy test pojedynczego cyklu z §3, potem zewnętrznego
z §7. Dla $y=1/k$ bierzemy punkty $1,1/2,1/3$ i przedziały
$[1/5,1/4],[1/10,1/6],[0,1/10]$. Dolny koniec służy wyłącznie
do zwiększenia $c$, pozostałe koszty obliczamy dla górnego końca.
Istotnie, gdy $\rho>0$, mamy $L<8$, więc $T>3\ge j_*+1$.
Stąd $c$ maleje słabo ze wzrostem $y$. Gdy $\rho=0$, mamy $c=0$.
Każdą stronę punktu $x$ sprawdzamy oddzielnie. Przyjmujemy
$a\in\{.80,.82,\ldots,1.60\}$ i sprawdzamy warunki z §6,
w tym $\lambda(u-H)\ge H$, nieujemność pozostałych mas
i $2r_{\max}N\le B_*$. Przy niezmienionych granicach na pozostałe
parametry większe $L$ podnosi $\lambda$ i obniża ograniczenie
$P_0$. Iloraz z $P_0$ w granicy na masy rośnie z $P_0$.

Dla końców ścieżki dzielimy $z_i$ co $.02$. Przy $z_i<.34$ zacieśniamy
$\eta_i$ przez (3) z lewym końcem zakresu $z_i$ i granicą
$s^2\le E/4$. Funkcja **endcost** wybiera w każdym zakresie stałe
$a_i,b$ z przedziału $[0,1]$ na podstawie środka zakresu.
W obu warunkach §7 zastępujemy $e_i^0$ przez $\min(\eta_i,E/(1-H))$.
Po tym podstawieniu wystarczą oba końce zakresu dla $z_i$,
bo minimum funkcji afinicznych po końcach zakresu $L$ jest wklęsłe.
Dla każdego zestawu danych program potwierdza przynajmniej jeden
dopuszczalny wybór mas. Tym samym (1) obejmuje wszystkie przeszkody,
co kończy dowód.
