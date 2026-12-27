# 048 · H47 dla pakowań par i dużych podrodzin pięciokątów

Rozpatrzmy ustalony rozkład na $t\ge1$ rozłącznych krawędziowo pięciokątów.
Stosujemy definicje zgodności i dopuszczalnej pseudometryki z
[045](../045-wzor/README.md).

**Twierdzenie.** Niech $\lambda_B\ge0$ będą wagami niezgodnych podrodzin
$B$, przy czym $\sum_{B\ni C}\lambda_B\le1$ dla każdego cyklu $C$.
Jeżeli każda podrodzina o dodatniej wadze ma **dwa albo co najmniej 32 cykle**,
to dla $\nu=\sum_B\lambda_B$ zachodzi
$$
\kappa_{\rm P}\le 4t+\frac{(t-\nu)^2}{4(3t+\nu)}.
$$
Nie ograniczamy liczby punktów tabeli ani liczby różnych podrodzin.
W §7 dopuszczamy również część pakowań z podrodzinami rozmiaru od 3 do 31.
W szczególności **przy $t\ge32\nu$ nie ma żadnego ograniczenia rozmiaru**.

### Wspólny parametr

Ustalmy dopuszczalną tabelę i jej średnicę $D=d(P,Q)$. Dla $D=0$
wynik jest oczywisty. Niech
$$
p=d/D,\quad s=\sqrt{1-D},\quad
M_z=\frac{(z+1)s^2+1/(4z)}D,\qquad
e_C=\sum_{ij\in E(C)}p_{ij}-4.
$$
Z [004, (1)](../004-rownosc/README.md) mamy $e_C\le M_z$ dla $z\ge2$.
Dla $s=0$ przechodzimy z $z$ do nieskończoności i dostajemy $e_C\le0$.
Dalej $s>0$. Wyznaczamy **raz dla całej tabeli**
$$
L=\max(3,1/(2s)),\qquad M=M_L=\min_{z\ge3} M_z .
$$

Udowodnimy dla każdej niezgodnej podrodziny $B$ rozmiaru $m=2$ lub $m\ge32$
$$
\sum_{C\in B} e_C\le(m-1)M. \tag{1}
$$
Suma nieujemnych strat $M-e_C$ w $B$ wynosi zatem co najmniej $M$.
Po przemnożeniu przez wagi i zsumowaniu dostajemy
$\sum_C e_C\le(t-\nu)M$. Ponieważ $2\nu\le t$, można wstawić
$z=(3t+\nu)/(t-\nu)\ge3$. Wówczas
$$
D(4t+(t-\nu)M_z)=4t+(t-\nu)/(4z),
$$
co daje tezę. Dla $m=2$ z [005](../005-nieparzyste/pieciokaty.md)
wynika, że suma obu cykli zawiera $K_4$. Test mas jednostkowych na klice
i ograniczenie czterech pozostałych krawędzi przez $D$ dają obwód łączny
co najwyżej $4+4D$. Zatem $\sum_{C\in B}e_C\le4s^2/D\le M$.

## 1. Zakres średnicy i kolorowanie dla $m\ge32$

Od tego miejsca sumy i minima po cyklach dotyczą tylko $B$. Niech
$$
d_C=M-e_C,\qquad \delta=\min_C d_C.
$$
Wykażemy wzmocnienie (1). Przypuśćmy, że
$$
\sum_C d_C<M+(m-32)\delta .
$$
Z porównania z $m\delta$ mamy $0\le\delta<M/32$.
Dla każdego $C$ pozostałe cykle mają łączną stratę co najmniej
$(m-1)\delta$, więc $e_C>31\delta\ge0$.
Przy $s\ge1/4$ mielibyśmy $L=3$ i
$32D\delta\ge32D(M_3-M_2)=32(s^2-1/24)>4s^2+1/12=DM$.
Dla $1/6\le s<1/4$ mamy $D\delta\ge D(M_3-M_{1/(2s)})=(6s-1)^2/12$.
Stąd $32(6s-1)^2<48s^2+1$, czyli $s<0.2205$.
Dla $s\le1/6$ mamy $M=s/(1-s)=1/(2L-1)$. W obu zakresach
$$
M<0.293,\quad L\delta<f^2,\quad f=0.166,\quad L^2M\ge9/5 .
$$
Istotnie, dla $L>3$ funkcja $L/(2L-1)$ maleje, a $L^2/(2L-1)$ rośnie.

Kolorujemy według bliższego końca średnicy, przy remisach zawsze wybierając $P$.
Zachowujemy oznaczenia z [026](../026-lokalizacja/README.md).
Mniejsza i większa odległość do końców średnicy w skali $p$ to $\ell_i,w_i$.
Piszemy $h_i=\ell_i+w_i-1$, $t_i=\ell_i-h_i$, $m_i=\ell_i-h_i/2$.
Z testu trzech punktów jak w [005, (6)](../005-nieparzyste/README.md)
$$
0\le h_i\le \min(\ell_i,s/(1-s))\le H=0.284,\quad
\ell_i\le U=(1+H)/2=0.642 .
$$
Dla $J_C=\sum_{i\in C}h_i$, $g_C=J_C-e_C$ test z 004 daje
$0\le (L-2)g_C\le Ld_C$. Każdy cykl ma jedną krawędź jednobarwną.
Istotnie, z [019, (1)](../019-piec/README.md) oraz
$e_C>31\delta$ mamy
$$
D\big[J_C-\tfrac89(e_C+\tfrac12)\big]
\le \tfrac{94}9 s^2-\tfrac{23}{72}
-\tfrac{17\cdot31}{108}[6s-1]_+^2<0 .
$$
Do $1/6$ wystarcza podstawienie prawego końca. Powyżej otrzymujemy
parabolę z ujemnym współczynnikiem wiodącym i ujemnym wyróżnikiem.
Teraz $e_C\le M<1/2$ i działa wprost §4 w 019.

Na cyklu $C_*$ o stracie $\delta$ mamy $g_*\le3\delta<0.073$.
Możemy więc zastosować [024, §§1–4](../024-polowa/README.md).
Po ustaleniu kolorowania i granic liczbowych tamten dowód używa tylko
$M\le0.351$, $H\le0.313$, $U\le0.657$, $g_*<0.073$ oraz testu z
parametrem większym od 2. Bierzemy nasz parametr $L$. Dla każdego punktu
$$
h_i\le\frac{1+r}{L}\ell_i+\frac{\delta}{r}\quad(0<r\le1/2).
\tag{2}
$$
W szczególności $h_i\le\ell_i/2+2\delta$ i $h_i-t_i\le4\delta$.

## 2. Koszt krawędzi sąsiednich

Zapiszmy dowolny cykl jako $(c,j,y,k,d)$ z jednobarwną krawędzią $cd$.
Używamy oznaczeń
$$
\begin{gathered}
X=\ell_c,\quad Y=\ell_d,\quad R=R_{cd}=X+Y-p_{cd},\\
z_j=p_{cj}-w_c,\quad z_k=p_{dk}-w_d,\quad b_i=1-p_{iy}\ (i=j,k),\\
Z=z_j+z_k-b_j-b_k,\qquad e_C=h_c+h_d-R+Z .
\end{gathered}
$$
Z [024, (3)](../024-polowa/README.md) mamy
$R\ge Yt_c+Xt_d$, $z_j\le\min(t_c,Xh_j)$, $z_k\le\min(t_d,Yh_k)$ oraz
$b_i\ge t_i-\ell_i h_y+(1-2m_i)t_y$.

Dla $q=6$ wykażemy $Uh_i-b_i\le qU\delta$. Jeżeli $1-2m_i\ge\ell_i$,
to $\ell_i\le(1+H)/3<1/2$, więc $b_i\ge t_i-4\ell_i\delta\ge h_i-6\delta$.
Przy $1-2m_i<\ell_i$ stosujemy $t_y\ge h_y-4\delta$, a potem $h_y\le H$.
Daje to
$$
b_i\ge (1-3H)\ell_i-(1-H)h_i+H-4(1-2m_i)\delta.
$$
Z (2) przy $r=0.2$ mamy $h_i\le0.4\ell_i+5\delta$.
Ponadto $1-2m_i\le2(U-\ell_i)$. Stąd
$$
Uh_i-b_i-qU\delta
\le [0.4(1+U-H)-(1-3H)]\ell_i-H
+[5(1+U-H)-qU+8(U-\ell_i)]\delta\le0.
$$
Współczynnik przy $\ell_i$ jest dodatni. Wystarczy podstawić $U$
oraz $\delta\le0.293/32$.

Z $b_i\ge0$ dostajemy $a h_i-b_i\le aq\delta$ dla $0\le a\le U$.
Jak w [026, (3)](../026-lokalizacja/README.md), z $R\ge Yz_j+Xz_k$
wynika dla $Z_+=\max(Z,0)$ oraz $0\le\alpha\le1$
$$
Z_+-\alpha R\le q(X+Y-2\alpha XY)\delta . \tag{3}
$$
Dla $\alpha=1$ czynnik przy $q\delta$ jest najwyżej $U$, a dla
$\alpha=2/3$ najwyżej $2U-4U^2/3$. Wystarczy sprawdzić rogi kwadratu.

## 3. Zależność od najlepszego cyklu

Niech $C_*=(a,j,y,k,b)$, $x=m_a\ge v=m_b$.
Z przesunięcia mas między $P,Q$ jak w [026, §2](../026-lokalizacja/README.md)
mamy dla $f_0=\sqrt{L\delta}<f$
$$
f_0^2\ge [1/2-x-v]_+^2+(L-2)R_{ab}.
$$
Do usunięcia $m_y$ wystarcza $(L-2)(1-H)>2f$.
Przy $x\le0.26$ minimum $[1/2-x-v]_+^2+2xv$ jest co najmniej $0.24^2$
jak w 026. To niemożliwe, gdyż
$R_{ab}\ge2xv-(M+2\delta)^2/8$, $L-2\ge1$ i
$f^2+(M+2\delta)^2/8<0.24^2$. Dla $0.26\le x\le0.31$ podstawiamy
$R_{ab}\ge(2x-H)v$. Po minimalizacji względem $v$ zostaje
$(2x-H)(1/2-x)-(2x-H)^2/4$, funkcja wklęsła przekraczająca $f^2$
na obu końcach. Zatem $x>0.31$, skąd $R_{ab}\ge2f_0v$ i $x\ge1/2-f_0$.

W kroku przeniesienia masy z §2 w 026 bierzemy $z=L$, $r=0.14$,
$\lambda=U+f$ oraz $u=(L-2)/2$. Mamy $w_a\le\lambda$,
$R_{ab}\ge(1-2f-H)m_b$ oraz
$r\le\min(3(1-2f-H)/8,(1-H)/4)$.
Dla $u>1/2$ można użyć $h_b\le\ell_b/2+\delta/u$ bezpośrednio
z 024. Wystarczy też użyć słabszej granicy z (2) i przyjąć $u=1/2$
w składniku błędu. Stąd dla każdej pary $c,d$ tej samej barwy
z [026, (5)](../026-lokalizacja/README.md) wynika
$$
R_{cd}\ge L\big[X(h_d-N\delta)+Y(h_c-N\delta)\big],
\qquad N=8.44. \tag{4}
$$
Istotnie, $(L-r)/(\lambda+r)\ge L$ i
$(L/r+8/3)/(L-r)\le N$. Gdy nawias jest ujemny, wystarcza $R_{cd}\ge0$.

## 4. Późniejszy koniec krawędzi

Przyjmijmy $h_c\ge h_d$ oraz $A=12.55$. Wykażemy
$$
E=h_c+2h_d-R+Z_+-M\le A\delta . \tag{5}
$$
Korzystamy z $h_c+h_d-R/L\le M$ z [023, §3](../023-koszty/README.md).
Niech $P_0=N+q/2$, $S=A-q(2U-4U^2/3)$. Mamy $0<S<P_0$.

Jeśli $h_d\le S\delta$, wystarcza $E\le h_d+Z_+-2R/3$ oraz (3).
Przy $S\delta<h_d\le P_0\delta$ piszemy $a=h_d/\delta$.
Gdyby $E>A\delta$, z (3) dla $\alpha=1$ wynikałoby
$h_c>M+(A-qU-2a)\delta\ge P_0\delta$, bo $3P_0+qU\le32+A$.
Wtedy w (4) wolno zmniejszyć $L$ do 3, korzystając też z $R\ge0$.
Po wstawieniu (4) do $E\le h_d+q(X+Y)\delta-2R/3$ współczynnik
przy $Y$ jest niedodatni, a przy $X$ nieujemny. Stąd
$E/\delta\le a+U(q-2(a-N))\le A$, jak widać na końcach $S,P_0$.

Pozostaje $h_d\ge P_0\delta$. Jak w 026 łączymy definicję $E$
z testem mas z wagami $\theta=0.29$ i $1-\theta$. Dostajemy
$$
E\le \theta(h_c-M)+(1+\theta)h_d-(2+\theta)R/3+q(X+Y)\delta .
$$
Stosujemy (4), a następnie zwiększamy $q$ w ostatnim wyrazie do $2L$.
Współczynniki przy $X,Y$ pozostają niedodatnie, bo
$(2+\theta)(P_0-N)/3\ge2$.
Z (2) podstawiamy dolne granice na $X,Y$ z $r=0.27$, $B_0=1/r$.
Przy $x=h_c/M$, $y=h_d/M$, $v=\delta/M$ mamy
$P_0v\le y\le x\le1$ i $P_0>B_0$. Górna granica na $x$ wynika z testu
trzech punktów $h_c\le s/(1-s)=\min_{z>0}M_z\le M$.
W części o niedodatnim znaku
zmniejszamy wspólny czynnik $L^2M$ do $9/5$. Stąd
$$
\begin{aligned}
E/M\le{}&\theta(x-1)+(1+\theta)y
-\alpha\big((x-B_0v)(y-Nv)+(y-B_0v)(x-Nv)\big)\\
&+\beta v(x+y-2B_0v),\\
\alpha={}&3(2+\theta)/(5(1+r)),\qquad \beta=3q/(5(1+r)).
\end{aligned}
$$
Wystarczy $x=1$ oraz $x=y$ przez afiniczność w $x$.
Przy $x=1$ wystarczy $y=P_0v$ i $y=1$, a ten ostatni punkt leży
na przekątnej. Po wyłączeniu czynnika $v$ w pierwszym punkcie
oraz maksymalizacji paraboli na przekątnej wystarczą kolejno
$$
\begin{aligned}
(1+\theta)P_0-\alpha((1-B_0v)(P_0-N)+(P_0-B_0)(1-Nv))
+\beta(1+(P_0-2B_0)v)&\le A,\\
(1+2\theta)B_0v-\theta+
\frac{(1+2\theta+2(\alpha(N-B_0)+\beta)v)^2}{8\alpha}&\le Av .
\end{aligned}
$$
[Skrypt](sprawdz.py) sprawdza końce $v=0,1/32$. Pomiędzy nimi
stosujemy wypukłość.

## 5. Punkty wewnętrzne

Niech $\rho=R_{jk}=\ell_j+\ell_k-p_{jk}$. Potrzebujemy
$$
e_C+F_0\le M+A\delta,\qquad
F_0\in\{h_j,\ h_y,\ h_j+h_k-\rho\}. \tag{6}
$$
Ostatni przypadek zakłada $\ell_j,\ell_k\le1/3$.
Stosujemy [026, §4](../026-lokalizacja/README.md) z funkcją
$G(X)=\max(X,(X-H)/H)$ **we wszystkich trzech przypadkach**.
Uzasadnienie jest wspólne. Jeśli $G(X)>X$, to
$t_c\ge X-H\ge G(X)h_j$, a w przeciwnym razie można użyć $t_c\ge z_j$.
Analogicznie dla $d,k$. Oznaczamy $X_j=X$, $X_k=Y$ i drugi indeks przez $i'$.
Wynika stąd $M-e_C\ge F$ dla
$$
\begin{aligned}
F={}&w(1-(u+v)/L)h_y+w(u+v-1-w)\ell_y/L-uv\rho/L\\
 &+\sum_{i=j,k}\left[
 \left(r_i-r_i(1+w)/L-(1-r_i/L)X_i
 +(1-(1+w)/L)X_{i'}G(X_i)\right)h_i\right.\\
 &\hspace{35mm}\left.+r_i(w-r_i)\ell_i/L+(1-r_iw/L)b_i\right].
\end{aligned}
$$
Tu $r_j=u$, $r_k=v$. Trójki $(u,v,w)$ w kolejności z (6) to
$(3/4,1/4,3/4)$, $(1/2,1/2,1/2)$, $(3/4,3/4,3/4)$.
Wystarczy $F_0-F\le A\delta$ dla $1/L=1/3$ i $1/L=0$.
To porównanie form liniowych dla tych samych danych z tabeli.
Wykorzystujemy wyłącznie warunki niezależne od $1/L$.

**Koniec $1/L=1/3$.** Na prostokątach o węzłach $0,p_0=H/(1-H),U$
funkcja $F$ jest afiniczna osobno w $X,Y$. Gdy jeden argument jest zerem,
najgorszy drugi argument to $U$. W drugim i trzecim przypadku używamy
symetrii $j,k$. Zostaje 14 porównań. W [skrypcie](sprawdz.py) litery
x, y, b oznaczają kolejne przypadki (6), a dwa dalsze znaki kodują
$X,Y$ z literą p dla $p_0$. Wagi podano w jednostkach $1/10000$ dla
następujących wyrażeń w kolejności z [026, §4](../026-lokalizacja/README.md).

1. Dla $i=j,k,y$ bierzemy $h_i-\ell_i$ oraz $h_i-(1+r)\ell_i/3$
   przy $r=0.22,0.4,0.5$.
2. Dla $i=j,k$ bierzemy $(1-H)\ell_i-h_i-b_i$, $(1-H)\ell_y-h_y-b_i$,
   $\ell_i-h_i-Uh_y-b_i$.
3. Tylko dla b dodajemy $\ell_i-h_i+\ell_y/3-2h_y/3-b_i$ dla $i=j,k$.
4. Na końcu bierzemy $\rho-2\ell_j,\rho-2\ell_k$.

Wszystkie wyrażenia są niedodatnie poza trzema na punkt z parametrem $r$,
ograniczonymi przez $\delta/r$ na mocy (2). W każdym porównaniu
nieujemna kombinacja dominuje $F_0-F$ po współczynnikach.
Suma wag przy wyrażeniach z $r$ po podzieleniu ich przez odpowiednie $r$
nie przekracza $A$.

**Koniec $1/L=0$.** Zmniejszamy $G(X_i)$ do $X_i$ i piszemy
$a_i=X_i(1-X_{i'})$. Wtedy
$$
F\ge w h_y+\sum_{i=j,k}((r_i-a_i)h_i+b_i).
$$
Mamy $h_i-b_i\le4\delta+Uh_y$ oraz
$b_i\ge(1-H)\ell_y-h_y\ge(1-2H)h_y-4\delta$.
W pierwszych dwóch przypadkach współczynniki przy $h_j,h_k$ w górnej
granicy $F_0-F$ zastępujemy ich dodatnimi częściami $c_j,c_k$.
Ich suma $c$ wynosi najwyżej odpowiednio $0.9,0.15$, co sprawdzamy
w rogach kwadratu przez wypukłość względem każdego argumentu z osobna.
W pierwszym przypadku wystarcza
$F_0-F\le4c\delta+(cU-3/4)h_y$. W drugim zachowujemy
$-(1-c_i)b_i$ i otrzymujemy
$$
F_0-F\le 8\delta+(1/2+cU-(2-c)(1-2H))h_y\le8\delta .
$$
W trzecim przypadku $1/4+a_i\le1$ oraz $\ell_i\le1/3$.
Zatem $h_i-b_i\le16\delta/3$ jak na początku §2.
Stąd $F_0-F\le32\delta/3$. To kończy dowód (6).

## 6. Rozliczenie niepokrytej krawędzi

Jak w [026, §5](../026-lokalizacja/README.md) zakazujemy S na wszystkich
pozycjach $j,y,k$ w podrodzinie $B$. W kolejności nierosnących $h_i$
przy ustalonej regule dla remisów wybieramy do S każdy dozwolony punkt,
który nie ma wybranego sąsiada po krawędzi jednobarwnej.
Gdyby każda taka krawędź miała wybrany koniec, dokładnie jeden punkt
każdego cyklu zmieniłby kolor na S i uzyskalibyśmy zgodność.

Niepokryta krawędź $ab$ należy do cyklu $C_0$. Każdemu z $a,b$
przypisujemy inny niż $C_0$ cykl, który zakazuje tam S albo zawiera
krawędź jednobarwną do wcześniej wybranego sąsiada.
W cyklu $C$ z wcześniejszym końcem $c$ mamy $h_c\ge h_d$,
a przypisane punkty należą do $\{d,y\}$ albo do $\{j,k\}$.
Z (5) i (6) mamy $e_C+h_i\le M+A\delta$ dla każdego takiego punktu.

Gdy wskazano dwa różne cykle, korzystamy z
$e_{C_0}\le h_a+h_b+qU\delta$ z (3).
Spośród pozostałych $m-3$ cykli wystarczy 29 do pokrycia kosztu
$(2A+qU)\delta\le29\delta$.
Gdy wskazano jeden cykl $C$, wystarczy $e_C+e_{C_0}\le M+30\delta$.

* Jeśli $\ell_a\ge1/3$ po ewentualnej zamianie końców, to albo
  $h_a\le N\delta$, albo $h_b-R_{ab}\le N\delta$ z (4) i $R_{ab}\ge0$.
  Do drugiego punktu stosujemy granicę z kosztem $A\delta$.
  Na $C_0$ mamy $Z\le2qU\delta$. Łączny koszt to $(A+N+2qU)\delta$.
* Przy obu długościach do $1/3$ i parze $\{j,k\}$ stosujemy ostatni
  przypadek (6) oraz $Z\le2qU\delta$ na $C_0$. Składnik $\rho$
  jest równy $R_{ab}$. Koszt to $(A+2qU)\delta$.
* Przy obu długościach do $1/3$ i parze $\{d,y\}$ mamy
  $z_k\le\ell_d(h_k-t_k)\le4\delta/3$ i $b_k\ge t_y-4\delta/3$
  z Ptolemeusza i (2). Stąd $h_y+z_k-b_k\le20\delta/3$.
  Na $C$ stosujemy (5) po pominięciu $Z_+$ oraz $z_j-b_j\le qU\delta$.
  Na $C_0$ stosujemy (3) dla $\alpha=1$.
  Koszt to $(A+20/3+2qU)\delta$.

Każdy z trzech kosztów jest najwyżej $30\delta$.
W obu przypadkach zostaje jeszcze $m-32$ cykli o stracie co najmniej
$\delta$ każdy. Zatem $\sum_{C\in B}d_C\ge M+(m-32)\delta$,
sprzecznie z §1. To dowodzi wzmocnienia (1).

## 7. Dopełnienie małych podrodzin

Zachowujemy ograniczenia wag dla każdego cyklu. Zamiast warunku
na rozmiar każdej podrodziny wystarczy
$$
\sum_B\lambda_B r(|B|)\le t,\qquad
r(2)=2,\quad r(m)=32\quad(m\ge3).
$$
Rzeczywiście, dowód (1) w §§1–6 działa również dla list cykli
z powtórzeniami. W §6 rozróżniamy wystąpienia cykli na liście.
Wielokrotne wystąpienie tej samej krawędzi jednobarwnej nie zmienia
wyboru zachłannego. Powtórzenie niepokrytej krawędzi nie blokuje jej
końców, bo ponownie są jej końcami i nie wybrano żadnego z nich.
Przy $m=2$ nadal korzystamy z rozłączności krawędzi
dwóch pierwotnych cykli.

Niech $\eta=\min_C d_C$ w całej rodzinie. Do każdej niezgodnej podrodziny
rozmiaru $3\le m\le31$ dopisujemy $32-m$ wystąpień cyklu o stracie $\eta$.
Lista pozostaje niezgodna. Ze wzoru (1) zastosowanego do listy wynika
$$
\sum_{C\in B}(d_C-\eta)\ge M-r(m)\eta .
$$
Dla $m=2$ ta sama nierówność wynika z (1). Dla $m\ge32$ korzystamy
ze wzmocnienia (1) z §6, gdyż $\min_{C\in B}d_C\ge\eta$.
Ważymy i sumujemy. Ponieważ $d_C-\eta\ge0$, otrzymujemy
$$
\sum_C d_C\ge \nu M+\left(t-\sum_B\lambda_B r(|B|)\right)\eta\ge\nu M .
$$
Zakończenie jest takie samo jak przy (1). Jeśli $t\ge32\nu$,
warunek jest spełniony automatycznie.
