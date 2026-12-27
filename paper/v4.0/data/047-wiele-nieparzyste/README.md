# 047 · Ułamkowe pakowanie niezgodnych podrodzin dla nieparzystych długości od 9

Niech graf prosty ma ustalony rozkład na $t\ge1$ rozłącznych krawędziowo
cykli tej samej nieparzystej długości $n\ge9$. Kładziemy $x=n-2$.
Zgodność podrodziny oznacza istnienie wspólnego kolorowania A, B, S
z jednym S na każdym jej cyklu i naprzemienną ścieżką po usunięciu S.

Każdej niezgodnej podrodzinie $I$ przypiszmy liczbę $\alpha_I\ge0$ tak,
by $\sum_{I\ni C}\alpha_I\le1$ dla każdego cyklu $C$. Niech
$\nu=\sum_I\alpha_I$. Dla pełnej relaksacji z [045](../045-wzor/README.md)
zachodzi

$$
\boxed{\displaystyle
\kappa_{\rm P}\le t(n-1)+\frac{(t-\nu)^2}{4(tx+\nu)}.}
$$

Można wziąć największą taką $\nu$. Dla każdego całkowitego
$0\le \nu\le t/2$ przykłady z [010](../010-trzy-klasy/README.md)
osiągają granicę. Rozłączne pary dają pakowanie wagi $\nu$, a usunięcie
jednego cyklu z każdej pary przywraca zgodność, więc większe pakowanie
nie istnieje.

**Porównanie z [046](../046-pakowanie/README.md).** Dla $\nu>0$
uzyskana tutaj dolna granica na stratę wynosi $\nu g_n(t/\nu)$,
gdzie we wzorze z 045 dopuszczamy argument rzeczywisty $m\ge2$.
Jest to poprawa także względem sumy z rozmiarami podrodzin.
Funkcja $g_n(m)=(2x+1)/(4x^2)-(x+1)^2/[4x^2(mx+1)]$ jest
ściśle rosnąca i ściśle wklęsła. Z nierówności Jensena wynika
$$
\sum_I\alpha_I g_n(|I|)
\le\nu g_n\left(\frac{\sum_I\alpha_I|I|}{\nu}\right)
\le\nu g_n(t/\nu).
$$
Druga nierówność korzysta z ograniczeń po każdym cyklu.
Co najmniej jedna jest ostra, jeżeli podrodziny o dodatniej wadze
mają różne liczebności lub choć jeden cykl nie jest w pełni obciążony.

## 1. Jeden parametr dla wszystkich podrodzin

Każda niezgodna podrodzina ma co najmniej dwa cykle, więc $\nu\le t/2$.
Dla $\nu=0$ wystarczy granica pojedynczego cyklu. Przypuśćmy, że dla
$\nu>0$ suma obwodów przekracza prawą stronę twierdzenia. Wybierzmy
dowolną parę średnicową $P,Q$, piszmy $D=d(P,Q)>0$, $p=d/D$,
$s=\sqrt{1-D}$ oraz

$$
L=\frac{tx+\nu}{t-\nu}\in[x,2x+1],\quad
M=\frac{(L+1)s^2+1/(4L)}D,\qquad
e_C=Y_C/D-(n-1).
$$

W [004, (1)](../004-rownosc/README.md) bierzemy $z=L$.
Stąd $e_C\le M$. Założone przekroczenie jest równoważne
$\sum_C(M-e_C)<\nu M$. Wobec ograniczeń pakowania

$$
\sum_I\alpha_I\sum_{C\in I}(M-e_C)\le\sum_C(M-e_C)<\nu M.
$$

Istnieje zatem niezgodna podrodzina $I$, w której
$$
\sum_{C\in I}(M-e_C)<M,\qquad 0<e_C\le M \quad(C\in I). \tag{1}
$$

Ograniczenie na $s$ pochodzi z **całej** rodziny. Średni obwód przekracza
$n-1+(x+1)/(4L(L+1))$. Z [004, (1)](../004-rownosc/README.md) dla
$y\ge(x+1)/2$ dostajemy

$$
\frac{x+1}{4L(L+1)}<\frac1{4y}-(x-y)s^2 .
$$

Jak w [014, §1](../014-obrecz/README.md), dla $y=(x+1)/2$ wynika
$s<1/x$. Przy $7\le L<10$ potrzebujemy też
$$
s\le\frac{1+\sqrt{1-56/(L(L+1))}}{14}. \tag{2}
$$
Dla $x=7$ najpierw bierzemy $y=4$, co daje $s<1/8$.
Potem podstawiamy $y=1/(2s)$ i rozwiązujemy nierówność kwadratową
(przy $s=0$ granica jest oczywista). Przy $x\ge9$ mamy $L\ge9$,
a prawa strona (2) jest większa niż $1/9$.

Od tej chwili używamy wyłącznie cykli z $I$. Barwy wyznacza bliższy
koniec średnicy, przy remisie zawsze ten sam. Z [014, §1](../014-obrecz/README.md)
każdy cykl ma jedną krawędź jednobarwną, bo $e_C>0$ i $s^2<1/49$.
Dowód z 014, §2–6 dla $L\ge7$ wyklucza nieparzystą obręcz. Używa
jedynie (1), $s<1/x$ i $L\ge7$ w tym zakresie. Zgodnie
z [016, §1](../016-dziewiec/README.md) pozostaje nieparzysta ścieżka
krawędzi jednobarwnych między punktami zablokowanymi. Blokada oznacza
wystąpienie w cyklu poza końcami jego krawędzi jednobarwnej.
Długości od trzech wyklucza 016, §2. Tam również wystarcza (1),
$L\ge7$ i $s<1/x$.

Pozostaje ścieżka długości jeden. W [016, §3](../016-dziewiec/README.md)
użyto związku $L\ge7+8/(|I|-1)$, którego tutaj nie zakładamy.

## 2. Dwa końce jednej krawędzi

Niech $fg$ będzie jednobarwną krawędzią cyklu $B$ o obu końcach
zablokowanych. Przypiszmy każdy koniec jednemu cyklowi, który go blokuje.
Dla takiego cyklu $C\ne B$ zbiór przypisanych punktów oznaczamy przez $F$.

Dobierzemy w §6 granicę $s_0\ge s$, $s_0\le1/7$. Kładziemy
$H=s_0/(1-s_0)$, $u=(1+H)/2$, $v=(1+H)^2/2$, $E=4s_0^2$.
Niech $l_i,w_i$ będą mniejszą i większą odległością od $P,Q$ w skali $p$,
$h_i=l_i+w_i-1$, $t_i=l_i-h_i$. Z 014 i [017, §1–2](../017-siedem-krotka/README.md)

$$
0\le h_i\le\min(l_i,2s_0\sqrt{l_i},H),\qquad l_i\le u.
$$

Przy tej samej barwie mamy
$$
R_{ij}=l_i+l_j-p_{ij}\ge l_j t_i+l_i t_j,\qquad p_{ij}\le v.
$$
Dla barw różnych mamy
$$
K_{ij}=w_i+w_j-1-p_{ij}\le l_i l_j,\qquad
\xi_{ij}=[p_{ij}-w_i]_+\le\min(l_i h_j,\eta_i l_i),
\quad
\eta_i=\begin{cases}E&l_i\le1/3,\\H&l_i>1/3.\end{cases}
$$
W pierwszej nierówności używamy Ptolemeusza w postaci
$p_{ij}\ge w_i w_j-l_i l_j$. Dla $\xi_{ij}>0$ mamy $K_{ij}=-t_j-\xi_{ij}$.

Dla $\eta_i^0=\min(\eta_i,E/(1-H))$ z [017, (2)](../017-siedem-krotka/README.md)
wynika
$$
e_B\le\sum_{i=f,g}(h_i+\eta_i^0l_i)-R_{fg}.
$$
Dowód korzysta z dwóch kolejnych krawędzi przy każdym końcu poza $fg$.
Wystarczy więc dla każdego cyklu z przydziałem wykazać
$$
L(M-e_C)\ge L\sum_{i\in F}(h_i+\eta_i^0l_i)-L R_F,\quad
R_F=\begin{cases} R_{fg}&|F|=2,\\0&|F|=1.\end{cases} \tag{3}
$$
Po zsumowaniu dostaniemy sprzeczność z (1).

Oznaczmy jednobarwną krawędź $C$ przez $cd$, jej bliższy koniec średnicy
przez $P$, dalszy przez $Q$ (nazwy lokalne). Piszemy $X=l_c$, $Y=l_d$,
$R=R_{cd}$. Przy $c,d$ weźmy sąsiadów na ścieżce po usunięciu $cd$.
Odpowiednie poprawki $\xi$ oznaczamy przez $\xi_c,\xi_d$. Wtedy
$$
e_C\le h_c+h_d-R+\xi_c+\xi_d-\mathcal B, \tag{4}
$$
gdzie $\mathcal B$ to suma wybranych strat $1-p_{ij}$ na pozostałych
krawędziach ścieżki. Każdemu $i\in F$ przydzielamy stratę co najmniej
$t_i-\eta_i l_i$. Wybranemu sąsiadowi $J\notin F$ możemy dodatkowo
przydzielić stratę $b_J\ge\max(0,(1-H)l_J-h_J)$.
Krawędzie te są różne, gdy skierujemy ścieżkę po odcięciu obu skrajnych
krawędzi do punktu bez przydziału i weźmiemy krawędzie wychodzące.
W szczególności dla $0\le A\le L(1-H)$
$$
Lb_J-A l_J\ge-\frac A{1-H}h_J. \tag{5}
$$

Jeśli $X,Y\le U$, $0\le\lambda\le1$ oraz $\lambda(U-H)\ge H$, to
$$
\xi_c+\xi_d\le U h_J+\lambda R, \tag{6}
$$
gdzie $J$ ma największe $h_J$ wśród sąsiadów z dodatnią poprawką.
Przy braku poprawek pomijamy $J$. Istotnie, wystarczy
$X+Y-\lambda R/H\le U$. Podstawiamy $R\ge Y[X-H]_++X[Y-H]_+$
i sprawdzamy $X,Y\in\{0,H,U\}$ z odcinkowej afiniczności w każdej
zmiennej.

Test mas z $L+1,L$ na $P,Q$ i przeniesieniem po 1 z $P$ do $c,d$
daje $h_c+h_d-R/L\le M$. Z (4), (6) przy $U=u$, $\lambda=1-1/L$,
oraz $e_C>0$ dostajemy dla $i\in F$
$$
(1-H)l_i-H\le t_i-Hl_i<M+uH.
$$
W §6 wybieramy stąd wspólną granicę $l_i\le W\le u$.

## 3. Wspólny test dla cyklu z przydziałem

Stosujemy stałe
$$
r=1.8,\quad R_*=2.3,\quad a=1.6,\quad b=1.2 .
$$
Jeśli $F$ ma jeden punkt, uzupełniamy go drugim wystąpieniem z zerowymi
$l,h$, na bliższym końcu średnicy tego punktu. Wtedy nadal $R_F=0$.
Przeniesienie do dodatkowego wystąpienia nic nie zmienia, a odpowiadające
mu składniki w (3) i (4) są zerowe.

W teście z końca §2 początkowa energia $\sum_{i<j}m_i m_j p_{ij}$
może wzrosnąć o $LM$ według testu mas. Przeniesienie po 1 do $c,d$
daje wzrost $L(h_c+h_d)-R$. Aby uzyskać (3), do rozliczenia pozostaje
więc
$$
L(\xi_c+\xi_d)-(L-1)R. \tag{7}
$$
Na ten cel przeznaczamy dalszy przyrost energii oraz $L\mathcal B$,
po odjęciu $L\sum_{i\in F}(h_i+\eta_i^0 l_i)$.
Koszt do $LR_F$ możemy pominąć na mocy (3).

Przenosimy do obu $i\in F$ masy $m_i$ z ich bliższego końca średnicy.
Wystąpienia liczymy oddzielnie, także dla odległości zero.
Dla $z_i=h_i/l_i$ (zero przy $l_i=0$) oznaczmy
$$
V_i(m)=L(1-\eta_i-\eta_i^0+(m-2)z_i)-m(1+m).
$$
Po uwzględnieniu przypisanych strat i powyższego odjęcia wkład punktu
$i$ poza kosztem wzajemnym $m_fm_gR_F$ jest co najmniej
$$
\begin{cases}
V_i(m_i)l_i-m_i R,&i\text{ po stronie }P,\\
V_i(m_i)l_i+m_i(h_i-K_{ci}-K_{di}),&i\text{ po stronie }Q .
\end{cases} \tag{8}
$$
Tutaj $m_f,m_g$ oznaczają dwie masy, także po uzupełnieniu $F$.
Rachunek jest jak w [016, §3](../016-dziewiec/README.md).
Dla strony $P$ sam przyrost wynosi
$m_i(Lh_i+l_i-R_{ci}-R_{di})-m_i^2 l_i$, a z trójkąta
$R_{ci}+R_{di}\le2l_i+R$. Dla strony $Q$ przyrost wynosi
$m_i(Lh_i-t_i-K_{ci}-K_{di})-m_i^2 l_i$.

Gdy wybieramy sąsiada $J$ z dodatnią poprawką $\xi$ przy $c$
(ewentualnie zamieniamy nazwy $c,d$), przeniesienie do niego dodatkowej
masy $m$ z $Q$ poza kosztami z $F$ daje
$$
m(Lh_J+\xi-K_{dJ})-m^2 l_J. \tag{9}
$$
To wynika z $K_{cJ}=-t_J-\xi$. Użyjemy (9) tylko dla $J\notin F$.

## 4. Oba punkty po stronie $P$

Bierzemy $m_i=r$. Według §6 $V_i(r)\ge0$. Z (8) na koszty przy $R$
pozostaje $(L-1-2r)R$. W (6) bierzemy $\lambda=1-(1+2r)/L$,
$U=u$. Potrzebujemy jeszcze $Lu h_J$ tylko gdy jest dodatnia poprawka.
Wtedy $J\notin F$. Przenosimy do niego $a$. Koszt z oboma punktami
$F$ wynosi najwyżej $2arW l_J$ z $K_{iJ}\le l_i l_J$.
Ponieważ $K_{dJ}\le h_J$ z trójkąta, (9) razem z (5) daje co najmniej
$$
a\left(L-1-\frac{a+2rW}{1-H}\right)h_J\ge Lu h_J.
$$
To pokrywa (7).

## 5. Oba punkty po stronie $Q$

Stosujemy próg $q$ z §6. Przy braku dodatnich poprawek bierzemy
$m_i=r$. W (8) używamy $K_{ci}+K_{di}\le(X+Y)l_i\le(v+R)l_i$.
Pozostaje koszt najwyżej $2rW R\le(L-1)R$, bo
$V_i(r)+r(z_i-v)\ge0$.

### Gdy $X,Y\le q$

Wybieramy $J$ według (6) z $U=q$, $\lambda=1-1/L$.
Wystarczy uzyskać $Lq h_J$. Każdy punkt $i\in F$ inny niż $J$
otrzymuje masę $r$. Wkład (8) jest nieujemny, ponieważ
$K_{ci}+K_{di}\le2q l_i$ oraz $V_i(r)+r(z_i-2q)\ge0$.

Gdy $J\in F$, temu punktowi dajemy $R_*$ zamiast $r$.
Z (8), $K_{cJ}=-t_J-\xi$ oraz $K_{dJ}\le q l_J$ otrzymujemy
co najmniej
$$
[V_J(R_*)+R_*(1-q)]l_J\ge Lq h_J.
$$

Gdy $J\notin F$, przenosimy do niego $b$. Z trójkąta
$\sum_{i\in F}R_{iJ}\le2l_J+R_F$, więc dodatkowy koszt to najwyżej
$rb(2l_J+R_F)$. Całość kosztów przy $R_F$ wynosi najwyżej
$r(r+b)R_F\le LR_F$. Z (9), $K_{dJ}\le ql_J$ oraz (5)
uzyskujemy co najmniej
$$
b\left(L-\frac{b+2r+q}{1-H}\right)h_J\ge Lq h_J.
$$

### Gdy $X\ge q$ po uporządkowaniu $X\ge Y$

W tej części $J$ jest zawsze sąsiadem $c$ i $\xi=\xi_c$.
Wykorzystamy
$$
R\ge(q-H)Y+q[Y-H]_+,\qquad
\xi_d\le HY,\qquad \xi\le u h_J. \tag{10}
$$
Jeżeli $\xi=0$, bierzemy $m_i=r$. Tak jak przy braku dodatnich
poprawek wystarcza $(L-1-2rW)R\ge LHY$, co wynika z (10) i §6.

Gdy $\xi>0$ i $J\notin F$, bierzemy $m_i=r$ i przenosimy 1 do $J$.
Z trójkąta $p_{iJ}\ge p_{cJ}-p_{ci}$ mamy
$$
K_{ci}+R_{iJ}\le l_J+h_i-\xi.
$$
Zatem (8) po odjęciu kosztu $r R_{iJ}$ daje co najmniej
$$
[V_i(r)-rY]l_i-r(l_J-\xi)
\ge-rW[Y-H]_+-r(l_J-\xi).
$$
Użyliśmy $K_{di}\le Yl_i$ i $V_i(r)\ge rH$.
Po zsumowaniu wraz z (9) oraz (5) dostajemy, poza kosztem
$2rW[Y-H]_+$, co najmniej
$$
\left(L-\frac{1+2r+u}{1-H}\right)h_J+(1+2r)\xi\ge L\xi.
$$
Koszt oraz $L\xi_d$ pokrywa $(L-1)R$ na mocy (10) i §6.

Gdy $\xi>0$ i $J\in F$, dajemy $J$ masę $R_*$, a drugiemu punktowi
$r$. Wkład drugiego punktu wynosi co najmniej $-rW R$ jak przy
braku poprawek. Wkład $J$ z (8) wynosi co najmniej
$$
[V_J(R_*)+R_*(1-H)]l_J+R_*\xi-R_* W[Y-H]_+
\ge L\xi-R_* W[Y-H]_+ .
$$
Tutaj użyliśmy dokładnego $K_{cJ}$ oraz $K_{dJ}\le Y l_J$.
Koszt i $L\xi_d$ pokrywa $(L-1-rW)R$ z (10) i §6.

## 6. Sprawdzenie stałych

[Program](sprawdz.py) sprawdza rachunki na ułamkach. Dzielimy $[7,10]$
na 300 przedziałów długości $.01$ o końcach $L_0,L_1$. W każdym z nich
za $s_0$ bierzemy prawą stronę (2) dla $L_1$, zaokrąglając pierwiastek
w górę do wielokrotności $10^{-5}$. Przyjmujemy
$$
W=\min\left(u,\frac{M_0+(1+u)H}{1-H}\right),\qquad
M_0=\frac{(L_1+1)s_0^2+1/(4L_0)}{1-s_0^2}\ge M .
$$
Dla $L\ge10$ bierzemy $L_0=10$, $s_0=1/7$, $W=u$.
Wszędzie kładziemy $q=.24+.06(L_0-7)$.

Program sprawdza, że wystarcza masy na przeniesienia, łączny
współczynnik przy $R_F$ nie przekracza $L$ i że (5) wolno stosować
dla $A=a(a+2rW), b(b+2r+q), 1+2r+u$.
W przypadku $l_i\le1/3$ sprawdzamy nierówności dla $V_i$ w $z_i=0,1$.
Gdy $l_i>1/3$, mamy $z_i\le2s_0/\sqrt{l_i}<1/2$, więc wystarczą
$0,1/2$. Przy $l_i=0$ wszystkie potrzebne wkłady są zerowe.
Na tych końcach testujemy
$$
\begin{aligned}
V_i(r)&\ge rH,& V_i(r)+r(z_i-\max(v,2q))&\ge0,\\
V_i(R_*)+R_*(1-H)&\ge (L-R_*)u z_i,&
V_i(R_*)+R_*(1-q)&\ge Lq z_i .
\end{aligned}
$$
Sprawdzamy także trzy współczynniki przy $h_J$ w §4–5 i warunki
$$
\begin{aligned}
(L-1-2r)(u-H)&\ge LH,& (L-1-2rW)(q-H)&\ge LH,\\
(L-1-rW)q&\ge R_*W,&(L-1)q&\ge2rW.
\end{aligned}
$$
Pierwszy wiersz zapewnia też możliwość użycia (6) przy wszystkich
wskazanych parametrach. Przy ustalonych stałych wystarcza $L=L_0$.
W nierównościach z $V_i$ współczynnik wzrostu różnicy stron jest dodatni,
bo $\eta_i,\eta_i^0\le1/6$, $q\le u\le7/12$ i $z_i\le1$.
Pozostałe różnice rosną z $L$ lub są stałe. Dla pierwszego wiersza
wystarcza zauważyć, że już przy $L_0$ mamy $u-H,q-H\ge H$.

Daje to (3) dla wszystkich cykli z przydziałem, co kończy dowód.
Parametr $L$ był wspólny dla całego pakowania. Dowód wykorzystuje
ograniczenie (2) z założenia o średniej i nie rozstrzyga osobnego
pytania o dowolne $L$ niezależne od średnicy.
