# 040 · Ścieżka z dwiema blokadami wewnętrznymi

**Twierdzenie.** Przyjmijmy przekroczenie progu $T(t)$ i oznaczenia
z [035](../035-obrecz-pelna/README.md). Niech $6\le t\le9$.
W grafie krawędzi jednobarwnych nie ma prostej ścieżki długości
$m=2k+1\ge5$, której oba końce są zablokowane przez pięciokąty tej ścieżki.
Blokada oznacza wystąpienie punktu poza krawędzią jednobarwną.

Dowód wykorzystuje testy z [018, §2](../018-siedem-dluga/README.md) i 035.
Dla każdego końca rozliczamy dwie krawędzie przy środku pięciokąta,
który go blokuje. [Weryfikator](sprawdz.py) sprawdza
[certyfikat](certyfikat.txt.gz) przy użyciu biblioteki standardowej.

    python -B -X utf8 paper/v4.0/data/040-sciezka-wewnetrzna/sprawdz.py

## 1. Ścieżka i poprawki

Niech ścieżka ma kolejne punkty $f,y_1,\ldots,y_{2k},g$ barwy $P$.
Wybieramy $m$ pięciokątów jej krawędzi. Są różne, bo każdy ma tylko
jedną krawędź jednobarwną. W zapisie $(i,J,y,Z,j)$ punktami barwy $P$
są $i,y,j$. Każdemu końcowi $a\in\{f,g\}$ przypisujemy jeden z tych
pięciokątów, w którym $y=a$. Oba przypisania dotyczą różnych pięciokątów.
Innych wystąpień tych samych punktów nie wyróżniamy.

Stosujemy skalę $p=d/D$, gdzie $D$ jest średnicą, oraz wielkości
$s,L,M_z,M,e_C,g_C,\ell_i,w_i,t_i,h_i$ z 035, §1. Ustalamy
$s/(1-s)\le H\le2/5$, $U=(1+H)/2$. Mamy $h_i\le H$, $\ell_i\le U$.
Wybieramy $O,G$ jak w 035 dla tych $m$ pięciokątów, więc
$$
 \frac1k\sum_C e_C>2M+O,\qquad \frac1k\sum_C g_C\le G .
$$
Indeks $i$ w sumach po punktach oznacza tylko punkty wewnętrzne
$y_1,\ldots,y_{2k}$. Wprowadzamy
$$
 u=\frac1k\sum_i\ell_i,\quad v=\frac1k\sum_i h_i,\quad
 r=\frac{\ell_f+\ell_g}k,\quad h=\frac{h_f+h_g}k,\quad
 V=\frac1k\sum_{ij\ \text{na ścieżce}}R_{ij},\quad R_{ij}=\ell_i+\ell_j-p_{ij}.
$$
Niech $Y$ będzie sumą $h_y/k$ po pięciokątach bez przypisania.
Piszemy $\Omega=2(M-v)+V+O$. Tak jak w 035 liczymy po dwa wystąpienia
$J$ na pięciokąt, w tym $Z$ przy $j$. Przy końcu krawędzi $i$ piszemy
$\xi_i=p_{iJ}-w_i$, $b_J=1-p_{Jy}$. Mamy
$$
 e_C=h_i+h_j-R_{ij}+\sum_{J\in C}(\xi_i-b_J),\qquad
 \xi_i\le\min(t_i,\ell_i h_J).
$$
Zatem $\sum_J(\xi_i-b_J)/k>\Omega-h$.

Zastępujemy $\xi_i$ przez $\xi_i'=0$ przy $i=f,g$, a na pozostałych
pozycjach zostawiamy $\xi_i'=\xi_i$. Dla zwykłego pięciokąta kładziemy
$C_J=[\xi_i'-b_J]_+$. Dla pięciokąta przypisanego do $a$ kładziemy
$$
 C_J=[\xi_i'-b_J+t_a-[t_a-H\ell_a]_+/2]_+ .
$$
Przy każdym końcu usunęliśmy najwyżej $t_a-[t_a-H\ell_a]_+$, a dodaliśmy
$2t_a-[t_a-H\ell_a]_+$. Łącznie
$$
 \frac1k\sum_J C_J>\Omega+r-2h. \tag{1}
$$

Potrzebujemy dwóch granic $Y$. Dla dowolnego $q$ takiego, że
$0\le q\le1$ i $q\ell_a\le1-U$ przy obu końcach, zachodzi
$$
\begin{aligned}
 Y&\le G-V-2qr+(2q-1)h,\\
 Y&\le G-V-\frac{1-U}{U}\Omega-(2-1/U)h
             -\frac2U[(1-H)r-h]_+. \tag{2}
\end{aligned}
$$
Istotnie $g_C=R_{ij}+h_y+\sum_J(h_J-\xi_i+b_J)$.
Przy $y=a$ mamy $b_J\ge[t_a-\ell_a h_J]_+$, więc
$h_J-\xi_i+b_J\ge(1-U)h_J+[t_a-\ell_a h_J]_+\ge q t_a$.
To daje pierwszą granicę. Do drugiej wystarcza
$h_J-\xi_i+b_J\ge(1-U)(\xi_i-b_J)/U+b_J/U$
oraz $b_J\ge[t_a-H\ell_a]_+$ w obu wystąpieniach przy $a$.

## 2. Dwa testy mas

Niech $A$ oznacza pary $y_1y_2,\ldots,y_{2k-1}y_{2k}$, a $A'$ pozostałe
krawędzie ścieżki. Przez $V_A,V_{A'}$ oznaczamy sumy $R_{ij}/k$ na
odpowiednich zbiorach. Trójkąty z podstawami z $A$ dają wiersze
$$
 \sum_j p_{ij}=ku-kV_A+k\sigma_i,\qquad \sigma_i\ge0
$$
na punktach wewnętrznych. Startujemy od mas $k(z+1),kz$ w $P,Q$
dla $z\ge2$. Przenosimy z $P$ po jednostce do punktów wewnętrznych.
Po wstawieniu wierszy zapas do granicy energii podzielony przez $k^2$
wynosi $z(M_z-v)+V_A-\sum_i\sigma_i/(2k)$. W szczególności
$v\le M_z+V/z$.

Przy $z=L$ możemy dodatkowo przenieść po jednostce z $P$ do obu końców.
Wiersz od $f$ do punktów wewnętrznych ma sumę co najmniej
$ku-kV_{A'}+R_{fg}$. Wystarczy użyć $p_{f,y_1}$,
$p_{f,y_{2k}}\ge p_{g,y_{2k}}-p_{fg}$ i trójkątów na pozostałych parach
z $A'$. Podobnie dla $g$. Po podzieleniu przez $k^2$ dodatkowy wzrost
energii jest co najmniej $Lh-(1+1/k)r-2V_{A'}/k$.
Ponieważ $k\ge2$, lepszy z dwóch testów w sensie tych granic daje
zapas co najwyżej
$$
 \eta=1+1/k,\qquad
 d_0=L(M-v)+V+\min(0,\eta r-Lh),\qquad
 d=d_0-\frac1{2k}\sum_i\sigma_i\ge0 . \tag{3}
$$
Przy $Lh\ge\eta r$ wybieramy test z końcami. W przeciwnym razie używamy
tylko punktów wewnętrznych. Dla $\lambda=1-2/L$ i $\rho=1-2\eta/L$
prawa strona (1) jest co najmniej $2d_0/L+\lambda V+\rho r+O$.

Z par $A$ otrzymujemy również
$$
 u\le\frac12+\frac v2+\frac V{1-H},\qquad
 \frac1k\sum_i\ell_i^2\ge
 \max\left(\frac{u^2}2,(u-v/2)^2+\frac{v^2}8-V\right). \tag{4}
$$
Jak w 035, §2, dla $x_i=2\ell_i-h_i$ mamy $0\le h_i\le x_i\le1$ oraz
$x_i x_j-h_i h_j\le2R_{ij}$. Na parze
$x_i+x_j\le1+(x_i x_j-\min(x_i,H)\min(x_j,H))/(1-H)$.
Wystarczy sprawdzić $0,H,1$ przez odcinkową afiniczność.
To daje pierwszą granicę. Pierwszy składnik maksimum wynika z nierówności
Cauchy'ego. Do drugiego stosujemy
$\sum_A(x_i+x_j)^2\ge(\sum_i x_i)^2/k$,
$2\sum_A h_i h_j\le\sum_i h_i^2$ oraz $4\ell_i^2\ge x_i^2+3h_i^2$.
Daje to nawet $v^2/4$ zamiast $v^2/8$.

## 3. Jedno wystąpienie

Testy zapisujemy na wystąpieniach. Gdy kilka pozycji oznacza ten sam
wierzchołek, w tym $P$ lub $Q$, sumujemy masy w tym wierzchołku.
Odległości między jego wystąpieniami wynoszą zero.

Niech $C_J>0$, wtedy $\ell_J>0$. Przyjmijmy $z=t_J/\ell_J$.
Jak w 035, §3 przenosimy z $Q$ do $J$ masę $k[F]_+/2$, gdzie
$$
 F=L(1-z)-z-\frac1{k\ell_J}\sum_j(w_j-t_J-p_{jJ}).
$$
Suma obejmuje punkty wewnętrzne oraz oba końce, gdy wybraliśmy test
z końcami. Każdy składnik sumy jest co najmniej $-(1+z)\ell_J$,
więc $F\le L+3\le2L$. Tak jak w 035, (5), dla $\alpha\ge0$ i $f_*>0$
$$
 f_*d/\ell_J\ge\alpha F-\alpha^2/f_* . \tag{5}
$$

Przy wewnętrznym $i$ piszemy $l=\ell_i$, $w=w_i$,
$x=\xi_i/\ell_J=l-wz-e$, $e\ge0$. Na zwykłym pięciokącie mamy
$$
 C_J/\ell_J\le l-wz-e-[z-h_y]_+ . \tag{6}
$$
Na przypisanym pięciokącie z $y=a$ piszemy
$X=\ell_a$, $(t_a-b_J)/\ell_J=X-w_a z-e_a$, $e_a\ge0$.
Wtedy
$$
 C_J/\ell_J\le l+X-(w+1-HX)z-e-e_a. \tag{7}
$$
Rzeczywiście $t_J\le1/2$, więc $[t_a-HX]_+/2$ pokrywa
$(t_a-HX)t_J$. Przy skrajnej pozycji $i=f,g$ kładziemy $l=w=e=0$.
Wtedy (7) obejmuje też przypadek, w którym drugi koniec ścieżki
jest środkiem skrajnego pięciokąta. Na zwykłym pięciokącie pozycja
skrajna ma $C_J=0$.

Ustalmy górne granice $\bar u,\bar v,\bar r$ i dolną $\underline v$.
Wybieramy $\kappa=1$ lub $\kappa=2$, przy czym drugą wartość dopuszczamy
tylko wtedy, gdy $Lh\ge\eta r$ w całym badanym zakresie. Niech
$$
 D_*=L+1-\bar u+\bar v,\quad W=2-\bar u+\bar v,\quad
 A=L-\bar u-\bar r+2l/k,\quad
 E=(2-\bar u+\underline v)l-\bar u+w(\bar u-2l/k).
$$
Na zwykłym pięciokącie przyjmujemy $X=e_a=0$. Otrzymujemy
$$
\begin{aligned}
 F&\ge A+\kappa X/k-D_*z-(e+e_a)/k,\\
 F&\ge A+\kappa X/k-D_*z+(E-We-\sigma_i)/w-e_a/k. \tag{8}
\end{aligned}
$$
Przy skrajnej pozycji używamy tylko pierwszej granicy.

Aby to sprawdzić, najpierw uwzględnijmy wyłącznie punkty wewnętrzne
w sumie definiującej $F$. Dla każdego z nich
$w_j-t_J-p_{jJ}\le\ell_j\ell_J-t_j t_J$. Przy $i$ znamy dokładną wartość
$-\xi_i-t_J$, co poprawia granicę dla $F$ o $(2l-e)/k$.
Do drugiej granicy sumujemy
$p_{iJ}w_j\le w p_{jJ}+p_{ij}\ell_J$ i wstawiamy wiersz z §2.
Dostajemy
$$
 L(1-z)+z+\frac{(2-u+v)x-u-\sigma_i}{w}
$$
jako dolną granicę, bo opuszczamy nieujemny składnik $V_A/w$.
Można zwiększyć $u$ do $\bar u$, gdyż $x\ge-1$ z trójkąta.
Następnie rozwijamy $x=l-wz-e$ i ograniczamy $v$ jak w 035, §5.

Gdy test obejmuje końce, ich wkład do $F$ jest co najmniej $-r$.
Przy przypisaniu użycie dokładnego składnika dla $a$ poprawia tę granicę
o co najmniej $(2X-e_a)/k$. Gdy test pomija końce, wkład wynosi zero
i wystarcza $X/k\le r$. To uzasadnia (8).

## 4. Warunek wystarczający

Dobieramy $B,c,P_0,R_0\ge0$. Przy zwykłym pięciokącie kładziemy
$f_*=Bl-cl^2+P_0h_y$, przy przypisanym $f_*=Bl-cl^2+R_0X$.
W §5 sprawdzamy
$$
 f_*\ge0,\qquad C_J\le f_*d+\sigma_i/(2L), \tag{9}
$$
przyjmując $\sigma_i=0$ dla pozycji skrajnej.
Każdy wewnętrzny $i$ występuje dwa razy. Każdy środek liczymy dwa razy
na jego pięciokącie. Zatem
$$
 \frac1k\sum_J C_J
 \le 2d\left(Bu-\frac ck\sum_i\ell_i^2+P_0Y+R_0r\right)+2(d_0-d)/L .
$$
Dla $d_0=0$ jest to sprzeczne z (1). Dla $d_0>0$ do sprzeczności z (1)
wystarczy, z uwagi na $d\le d_0$,
$$
 Bu-\frac ck\sum_i\ell_i^2+P_0Y+R_0r\le
 \frac1L+\frac{\lambda V+\rho r+O}{2d_0}. \tag{10}
$$

## 5. Sprawdzenia lokalne

Dla przedziału $a\le l\le b$ kładziemy
$$
\begin{aligned}
 w_0&=\max(1/2,a,1-b),& w_1&=\min(1,1+H-a),\\
 A_0&=L-\bar u-\bar r+2a/k,&
 E_0&=\left[(2-\bar u+\underline v)a-\bar u+
          \min_{w_0\le w\le w_1}w(\bar u-2b/k)\right]_+ .
\end{aligned}
$$
W tym i następnym paragrafie $a,b$ oznaczają końce przedziałów.
Aby połączyć granice (8), użyjmy wag $\alpha-w\mu,w\mu$ z warunkami
$$
 \mu\ge0,\quad w_1\mu\le\alpha,\quad
 \alpha/k+(W-w_0/k)\mu\le1,\qquad
 2LH\mu\le1-z . \tag{11}
$$
Gdy $E_0=0$, używamy $\mu=0$. Wtedy oraz przy $E_0>0$ dostajemy
$$
 \alpha F\ge\alpha(A_0+\kappa X/k-D_*z)+\mu E_0
             -e-e_a-\sigma_i/(2L\ell_J),
$$
bo $(1-z)\ell_J=h_J\le H$. Dla litery kodującej $p>0$ i $n>0$
oznaczmy
$$
 q_{p,n}(z)=\min\left(\frac p{w_1},\frac{1/n-p/k}{W-w_0/k},
                         \frac{1-z}{2LHn}\right).
$$
Jeśli $0\le d'\le n$, wybór $\alpha=pd'$, $\mu=q_{p,n}(z)d'$
spełnia (11) przy nieujemnych składnikach minimum.
Gdy $E_0=0$, zerujemy $\mu$ bez zmiany iloczynu $\mu E_0$.

**Zwykły pięciokąt.** Przy $l>0$ używamy $d'=l$, $n=b$ i pierwszej
litery danego przedziału. Z (5) i (6) wystarczy warunek (10) z 035, §5
z nowymi $A_0,E_0,D_*,W$. Dla $q=q_{p,b}$ sprawdzamy przy $y'=0,H$
oraz $Z=(b+y')/(1+w_0)$
$$
 \min\left(p(A_0-D_*y')+q(H)E_0-1+w_0y'/b,\,
           p(A_0-D_*Z)+q(Z)E_0\right)
 \ge \frac{p^2}{B-cb+P_0y'/b}.
$$
Mianownik musi być dodatni. Wystarczają te cztery nierówności
z wklęsłości jak w 035. Przy $l=0$ mamy $C_J=0$.

**Przypisany pięciokąt, pozycja wewnętrzna.** Niech $0\le X\le T$,
gdzie $T$ oznacza lokalną granicę z §6, niezależną od progu $T(t)$,
i $Z(X)=(b+X)/(1+w_0-HX)$. Przy $C_J>0$ z (7) mamy $z\le Z(X)$.
Dla $X=T$ używamy drugiej litery $p'$, $d'=l+T$, $n=b+T$.
Sprawdzamy $p'(b+T)\ge pb$ oraz, dla $q=q_{p',b+T}$,
$$
 \min\left(p'A_0+q(0)E_0-1,\
 p'(A_0+\kappa T/k-D_*Z(T))+q(Z(T))E_0\right)
  (Bl-cl^2+R_0 T)\ge (p')^2(l+T). \tag{12}
$$
Wystarczy $l=a,b$ z wklęsłości lewej strony. Wymagamy także
$Bl-cl^2+R_0T>0$. Pierwszy test odpowiada $z=0$, gdzie pomijamy
$\kappa T/k$, a drugi $z=Z(T)$, gdzie
$(1+w_0-HT)Z(T)=b+T\ge l+T$. Dla $X=0$ te same dwa testy z $p$
wynikają ze sprawdzeń zwykłego pięciokąta przy $y'=0$.

Uzasadnimy przejście do wszystkich $X,z$. Na obu brzegach $z=0$
oraz $z=Z(X)$ interpolujemy liniowo wagi $\alpha,\mu$ pomiędzy
$X=0,T$. Warunki (11) pozostają prawdziwe, gdyż $Z$ jest wypukła.
Przy $z=0$ wystarczy
$$
 \alpha A_0+\mu E_0-(l+X)\ge\alpha^2/f_*.
$$
Po lewej jest funkcja afiniczna, po prawej wypukła, bo kwadrat dzielimy
przez dodatnią funkcję afiniczną. Przy $z=Z(X)$ wystarczy
$$
 \alpha(A_0+\kappa X/k-D_*Z(X))+\mu E_0\ge\alpha^2/f_*.
$$
Nawias jest wklęsły i nierosnący, bo $D_*\ge2$, $\kappa/k\le1$
i $Z'(X)\ge1/2$. Czynnik $\alpha$ jest nieujemny i niemalejący
z $p'(b+T)\ge pb$. Lewa strona jest więc wklęsła.
Jeśli $l=X=0$, mamy $C_J=0$ i interpolację można prowadzić
z $\alpha=\mu=\alpha^2/f_*=0$ w tym punkcie.
Teraz dla ustalonego $X$ interpolujemy w $z$ między brzegami.
Wagi mają to samo $\alpha$ na obu brzegach. Tym samym
$$
 \alpha(A_0+\kappa X/k-D_*z)+\mu E_0-(l+X)+(1+w_0-HX)z\ge\alpha^2/f_*
$$
na całym przedziale, co przez (5) i (7) daje (9).

**Przypisany pięciokąt, pozycja skrajna.** Mamy $l=w=0$.
Wybieramy $\alpha=pX$, $\mu=0$ z osobnej litery. Wystarczy $pT\le k$
i przy $A_0=L-\bar u-\bar r$, $Z=T/(1-HT)$
$$
 \min(pA_0-1,\ p(A_0+\kappa T/k-D_*Z))R_0\ge p^2 .
$$
To poprzedni rachunek przy $b=w_0=0$ z pierwszą granicą (8).

## 6. Sprawdzenie (10) na całym polu

Dla każdej pary $(t,k)$ weryfikator czyta nagłówek „para” z tymi liczbami.
Zaczyna od 16 równych przedziałów pokrywających $0.01\le s\le0.28$
jak w 035, §6. Wiersz „s” dzieli przedział na połowy, a „z” z liczbą
wymierną $z>2$ kończy jego podział. Dla przedziału $[a,b]$ bierzemy
$H=b/(1-b)$, $M^-=M_L(a)$, $M^+=M_L(b)$ i te same $O,G$ co w 035, §6.
Gdy $G<0$, przedział jest pusty. W pozostałych przypadkach skrypt
potwierdza $G>0$.

Zaczynamy od
$$
 0\le V\le G,\quad 0\le v\le M^++G/L,\quad
 0\le r\le\min(2U/k,G/\min(1,2(1-U)/U)).
$$
Pierwsza i trzecia granica wynikają z (2) przy $q=(1-U)/U$ oraz
$0\le h\le r$. Druga pochodzi z pierwszego testu w §2.
Na polu używamy dolnych i górnych granic oznaczonych kreskami.
Przyjmijmy $a_0=2-1/U,\ a_1=(1-U)/U$. Z (2) otrzymujemy
$$
 Y\le G-V-a_0(1-H)r-a_1\Omega ,
$$
bo druga prawa strona (2) jest największa przy $h=(1-H)r$.
Stąd oraz z testu mas zawężamy zakres $v$ do
$$
 M^-+\frac12\left(\underline V+O-
 \frac{G-\underline V-a_0(1-H)\underline r}{a_1}\right)
 \le v\le\min\left(M^++\bar V/L,M_{z_*}(b)+\bar V/2\right),
 \quad z_*=\max(2,1/(2b)).
$$
W (2) kładziemy $q=\min(1,(1-U)/\min(U,k\bar r))$ i bierzemy
$\Omega_0=2(M^--\bar v)+\underline V+O$. Dolną granicą $h$ jest
$$
 h_0=\max\left(0,\frac{2q\underline r-G+\underline V}{2q-1},
 \frac{2(1-H)\underline r+U(\underline V-G)+(1-U)\Omega_0}{3-2U}\right),
$$
gdzie środkowy składnik pomijamy dla $2q\le1$.
Z (3) i (4) dostajemy
$$
\begin{aligned}
 h&\le h_1=M^+-\underline v+(\bar V+\eta\bar r)/L,\qquad
 X\le T=\min(U,k\bar r,H+k(\bar r-h_0)),\\
 d_0&\le d^+=L(M^+-\underline v)+\bar V+\min(0,\eta\bar r-Lh_0),\\
 u&\le\bar u=1/2+\bar v/2+\bar V/(1-H).
\end{aligned}
$$
Granica dla $X$ używa $t_f+t_g=k(r-h)$. Wiersz „x” wymaga
$\underline v>\bar v$, $h_0>\bar r$, $d^+<0$ lub ujemnej wartości
pierwszego minimum poniżej. W przeciwnym razie sprawdzamy $d^+>0$.
Z (2) bierzemy
$$
\begin{aligned}
 Y_0&=\min\left(G-\underline V-\min(1,2q)\underline r,\
 G-\underline V-a_0(1-H)\underline r-a_1\Omega_0\right),\\
 \bar Y&=\min\bigg(Y_0,\
 G-\underline V-a_1\Omega_0-2(1-H)\underline r/U+(3-2U)h_1/U,\\
 &\hspace{42mm} G-\underline V-2q\underline r+[2q-1]_+h_1\bigg).
\end{aligned}
$$
Pojedyncza liczba 0, 1 lub 2 w wierszu oznacza podział na połowy
odpowiednio w $V,v,r$. Najpierw sprawdzamy niższą połowę.
Inny wiersz podaje $\kappa,B,c,P_0,R_0$, dwa słowa i osobną literę.
Przy $\kappa=2$ skrypt wymaga $Lh_0\ge\eta\bar r$.

**Oszacowanie liniowe.** Niech $C=\lambda\underline V+\rho\underline r+O$
oraz
$$
 g_V=\lambda/(2d^+),\quad g_v=LC/(2(d^+)^2),\quad g_r=\rho/(2d^+).
$$
Przy $d_0>0$ prawa strona (10) jest co najmniej
$$
 \frac1L+\frac C{2d^+}
 +g_V(V-\underline V)+g_v(v-\underline v)+g_r(r-\underline r).
$$
Istotnie $d_0\le d^+-L(v-\underline v)$, więc w składniku z $C$
można użyć stycznej do odwrotności w $d^+$.

Do pierwszych dwóch składników lewej strony (10) stosujemy (4).
Wystarczą górne granice dwóch funkcji wklęsłych
$$
 B u-c((u-v/2)^2+\underline v^2/8-V),\qquad Bu-cu^2/2.
$$
Bierzemy styczne odpowiednio w $(x,\bar v,\bar V)$ i $y$, gdzie
$x=\min(\bar u,\bar v/2+B/(2c))$, $y=\min(\bar u,B/c)$.
Dla $c=0$ bierzemy $x=y=\bar u$. W obu stycznych współczynnik przy $u$
jest nieujemny. Podstawiamy $u\le1/2+v/2+V/(1-H)$.
Jeśli $x$ lub $y$ jest mniejsze od $\bar u$, odpowiedni współczynnik
przy $u$ jest zerowy. Wartości obu oszacowań przy $(\bar V,\bar v)$
oraz ich nachylenia w $V,v$ wynoszą
$$
\begin{array}{c|c|c}
 F & F_V & F_v\\ \hline
 Bx-c((x-\bar v/2)^2+\underline v^2/8-\bar V)
 & (B-2c(x-\bar v/2))/(1-H)+c & B/2\\
 By-cy^2/2 & (B-cy)/(1-H)& (B-cy)/2 .
\end{array}
$$
Dla każdego wiersza odejmujemy od $F$ sumę
$\min(F_V,g_V)(\bar V-\underline V)+\min(F_v,g_v)(\bar v-\underline v)$.
Do mniejszej z otrzymanych wartości dodajemy
$P_0\bar Y+R_0\bar r-\min(R_0,g_r)(\bar r-\underline r)$.
Sprawdzamy, że wynik jest najwyżej $1/L+C/(2d^+)$.
To wystarcza do (10), bo dla każdej zmiennej porównujemy funkcje
afiniczne na obu końcach jej przedziału.

**Litery i dokładność.** Słowa mają wspólną długość $N$. Dzielą
$[0,U]$ na $N$ przedziałów. Litery od „A” do „Z” i od „a” do „k”
oznaczają kolejno $0.23,0.26,\ldots,1.31$. Pierwsze słowo podaje
$p$, drugie $p'$ z (12), ostatnia litera dotyczy skrajnej pozycji.

Stałe dobraliśmy numerycznie na siatce $P_0,c,p,p'$. Weryfikator używa
ułamków oraz w funkcji „lokalnie” liczb całkowitych w skali $10^9$.
Zaokrągla $T,H,\bar u,\bar v,\bar r,c$ i krok przedziału w górę,
$\underline v,B,P_0,R_0$ w dół. Zmianę granic dla $u,v$ wykonujemy
przed rozbiciem wzorów (8), jak w §3. Dla $A_0,E_0$ bierzemy granice
dolne, dla $D_*$ górną przy już ustalonym $\bar u$.
Wartości $Z$ zaokrąglamy w górę, a $q_{p,n}$ i lewe strony testów
w dół. Skrypt sprawdza dodatniość mianowników i potrzebne warunki
na wagi, a po ostatniej parze wymaga końca pliku.
Potwierdza 16 748 pól z wagami dla ośmiu par $(t,k)$.
