# 054 · Dalsze zakresy średnicy dla dowolnej długości nieparzystej

Niech $D$ będzie średnicą dopuszczalnej pseudometryki
z [045](../045-wzor/README.md), a $s=\sqrt{1-D}\ge0$.
Dla każdego cyklu nieparzystego długości
$m$ o obwodzie $Y_C$ zachodzi
$$
\boxed{\displaystyle e=Y_C/D-(m-1)\le M_z(s)=
\frac{(z+1)s^2+1/(4z)}{1-s^2}}
$$
w każdym z poniższych zakresów.

| Dolna granica $z$ | Górna granica $s$ |
|---:|---:|
| 2 | 0.277 |
| 2.05 | 0.2831 |
| 2.1 | 0.287 |

Dla $s\le1/4$ wystarcza [051](../051-srednica/README.md), gdyż
$M_z(s)-s/(1-s)=(2zs-1)^2/(4zD)$. Dla $s\ge1/4$ funkcja $M_z(s)$
rośnie słabo względem $z\ge2$. Wystarczy więc w każdym wierszu wziąć
podaną wartość $z$ i $1/4\le s\le s_0$, gdzie $s_0$ jest prawym końcem.
Dla trójkąta stosujemy [004, (1)](../004-rownosc/README.md).

## 1. Krawędź jednobarwna i jej sąsiedzi

Zachowujemy oznaczenia z 051, §§1–2. Piszemy
$$
\kappa=s^2/D,\qquad H=s_0/(1-s_0),\qquad U=(1+H)/2,\qquad
C=4s_0^2/(1-s_0^2),\qquad M=M_z(s_0).
$$
Na krawędzi jednobarwnej $ij$ test mas $2,2,1,1$ na $P,Q,i,j$
w skali $p=d/D$ oraz Ptolemeusz dają
$$
2(h_i+h_j)\le9\kappa+1-p_{ij},\qquad
p_{ij}\le(1+(h_i+h_j)/2)^2/2.
$$
Zatem $p_{ij}<u=(2+M_2(s))/3=(17+25\kappa)/24$. Istotnie,
$(1+(9\kappa+1-u)/4)^2/2<u$ na obu końcach przedziału
$1/15\le\kappa\le9/100$, więc przez wypukłość także w środku.
Przy $e>M_z(s)$ trzy krawędzie jednobarwne są wykluczone,
bo ich straty przekraczałyby $1-M_2(s)\ge1-M_z(s)$.
Jest więc dokładnie jedna taka krawędź $ab$.

Zakładamy $m\ge5$. Niech $P$ będzie bliższym końcem średnicy dla $a,b$,
$X=\ell_a\ge Y=\ell_b$, $R=X+Y-p_{ab}\ge Yt_a+Xt_b$.
Przy każdym końcu $i$ bierzemy krawędzie $iJ,JJ'$ ścieżki pozostałej
po usunięciu $ab$. Oznaczamy $x=\ell_i$, $y$ drugą z liczb $X,Y$,
$h=h_J$, $t=t_J$, $\beta=1-p_{JJ'}$, $\xi=p_{iJ}-w_i$.
Jak w 051 tylko strony z $\xi>\beta$ są używane. Dla pozostałych
podstawiamy $h=t=\xi=\beta=0$. Mamy
$$
\xi\le\min(t_i,xh-[1-2x]_+t),\qquad
e\le h_a+h_b-R+\sum_i(\xi_i-\beta_i). \tag{1}
$$

Przy masach $z-1,z,1,1$ na $P,Q,a,b$ energia w skali $p$ wynosi
$z(z+1)+z(h_a+h_b)-R$. Jej górna granica to
$(z+1/2)^2/D=z(z+1)+zM_z(s)$. Zatem $h_a+h_b\le M+R/z$.
Tak jak w 051, (4) otrzymujemy
$$
NR\ge Y[X+Y-M]_++(X-Y)\xi_b,\qquad N=1+Y/z. \tag{2}
$$
Jeżeli przeniesienie mas bez zmiany ich sumy zwiększy energię o $G$
ze znakiem, to z (1) mamy
$$
z(e-M_z(s))\le z\sum_i(\xi_i-\beta_i)-(z-1)R-G. \tag{3}
$$

## 2. Ograniczenia przy $J$

Dzielimy zakres $L=h+t$ na przedziały $[l,u]$ o końcach
$0,.05,.10,.15,.20,.25,.30,1/3,.4,.5,.6,U$. W każdym z nich trójka
$(h,t,\beta)$ spełnia
$$
\begin{gathered}
0\le h\le H,\quad t\ge0,\quad 0\le\beta\le Uh,\quad
l\le h+t\le u,\quad h+2t\le1,\quad h-t\le4s_0^2,\\
t-\beta\le u(C+\beta-h),\qquad
t-\beta\le E(h+t),\qquad
E=\begin{cases}4s_0^2&u\le1/3,\\H&u>1/3.\end{cases}
\end{gathered}\tag{4}
$$
Pierwszy wiersz wynika z (1), $\ell_J\le w_J$, a także z
$h-t=2h-\ell_J\le2h-h^2/(4s_0^2)\le4s_0^2$ dla używanej strony.
Piszmy $h'=h_{J'}$, $t'=t_{J'}$. Z Ptolemeusza i testu mas
jednostkowych na $P,Q,J,J'$ mamy
$$
t-\beta\le Lh'-(w_J-L)t'\le Lh',\qquad h+h'\le C+\beta.
$$
Gdy $u\le1/3$, to $w_J-L\ge L$ i $t-\beta\le L(h'-t')\le4s_0^2 L$.
To dowodzi (4).

## 3. Zmiana energii

Wybieramy $r=p_*X$, $q=o_*Y$ z przedziału $[0,1]$ i $\lambda\in[0,1]$.
Przy końcu $a$ przenosimy z $Q$ do $J$ masę $r$ i przy $b$ analogicznie
masę $q$, zawsze tylko na używanej stronie. Dla lokalnego wzoru przy $b$
zamieniamy $r,q$ i zastępujemy $\lambda$ przez $1-\lambda$.
Łącznie przenosimy najwyżej $2\le z$. Zmiana energii jest co najmniej
$$
G_0=\sum_i r\left[
(z-r-q)h-(r+\lambda q)t-
(1-(1-\lambda)q)y(h+t)+(1+\lambda q)\xi
\right]. \tag{5}
$$
Jest to [051, (6)](../051-srednica/README.md) z inną średnią.
Dokładniej, przy $a$ oznaczmy $K_{bJ}=w_b+w_J-1-p_{bJ}$.
Zmiana od przeniesienia do $J$ wynosi $r(zh+\xi-K_{bJ})-r^2\ell_J$.
Niech $V$ będzie analogicznym sąsiadem $b$. Przy dwóch używanych
stronach wyraz mieszany to $-rq(\ell_J+\ell_V-p_{JV})$.
Stosujemy dwie nierówności trójkąta
$$
\ell_J+\ell_V-p_{JV}
\le\lambda(\ell_J+h_V-\xi_a-K_{aV})
+(1-\lambda)(\ell_V+h_J-\xi_b-K_{bJ}).
$$
Jeśli druga strona jest nieużywana, można wprowadzić jej formalne $q$
przed oszacowaniem $K_{bJ}$. Wkład przy $a$ zmienia się wówczas o
$rq[-h-\lambda t+(1-\lambda)K_{bJ}+\lambda\xi]\le0$,
bo $K_{bJ}\le h$ z trójkąta, a $\xi\le h$ z (1).
Teraz $K_{bJ}\le y(h+t)$ z Ptolemeusza i analogiczna nierówność
po drugiej stronie dają (5).

### Dodatkowa masa przy końcu $a$

Od tej chwili $r,q,\lambda$ bez zamiany odnoszą się do strony $a$.
Możemy wybrać $\alpha=0$, a gdy $u\le1/3$ i $2\alpha+q\le r$,
także $\alpha\in\{.05,.10,.20\}$. Uzyskamy
$$
G\ge G_0+\alpha\left[
\left(\frac{1-\alpha-q}{u}+r\right)(t-\beta)-2Y\right]. \tag{6}
$$
Jeśli strona $a$ jest nieużywana lub $t\le\beta$, wystarczy nie wykonywać
dodatkowego przeniesienia. W pozostałych przypadkach przenosimy z $P$
do $J'$ masę $\alpha\le z-1$. Niech $R_{iJ'}=\ell_i+\ell_{J'}-p_{iJ'}$.
Przyrost energii po tym przeniesieniu wynosi
$$
\alpha\left[
zh'+(1-\alpha)\ell_{J'}-R_{aJ'}-R_{bJ'}
+r(t+t'-\beta)-qK_{J'V}\right],
$$
gdzie składnik z $q$ pomijamy, gdy strona $b$ nie jest używana.
Rzeczywiście wyrazy mieszane z przeniesieniami z $Q$ wynoszą
$-\alpha rK_{J'J}$ i $-\alpha qK_{J'V}$, a $K_{J'J}=\beta-t-t'$.
Mamy $K_{J'V}\le h'$, $R_{aJ'}\le2\ell_{J'}$, $R_{bJ'}\le2Y$.
Ponieważ $z\ge2$, w nawiasie zostaje co najmniej
$$
(1-\alpha-q)h'-(1+\alpha-r)t'+r(t-\beta)-2Y.
$$
Warunek $2\alpha+q\le r\le1$ daje $1-\alpha-q\ge1+\alpha-r\ge0$,
a z §2 mamy $h'-t'\ge(t-\beta)/L\ge(t-\beta)/u$. To dowodzi (6).

## 4. Sprawdzenie na ułamkach

Mnożymy (3) przez $N$ i korzystamy z (2), (5), (6).
Na stronie $a$ używamy $m_a=0$, na stronie $b$ używamy
$m_b=(z-1)(X-Y)$. Przy $b$ znów stosujemy zamianę z (5).
Definiujemy
$$
\begin{aligned}
T_i&=N(z-r(1+\lambda q))-m_i,\\
A_i&=T_i x-Nr(z-r-q-(1-(1-\lambda)q)y),\\
B_i&=Nr(r+\lambda q+(1-(1-\lambda)q)y)-T_i[1-2x]_+,\\
F_i&=A_i h+B_i t-Nz\beta.
\end{aligned}\tag{7}
$$
Jeśli $T_i\ge0$, można zastosować (1) do $\xi_i$. Wystarczy wtedy wykazać
$$
F_a+F_b-N\alpha\left[
\left(\frac{1-\alpha-q}{u}+r\right)(t-\beta)-2Y\right]
\le(z-1)Y[X+Y-M]_+. \tag{8}
$$
W nawiasie dane należą do strony $a$.

[Skrypt](sprawdz.py) sprawdza (8) na całym obszarze $0\le Y\le X\le U$.
Przyjmuje po kolei trzy pary $(z,s_0)$ z tabeli. Dzieli obszar prostymi
$X=1/2$, $Y=1/2$, $X+Y=M$ i rozcina powstałe wielokąty na sześć trójkątów.
Na każdym trójkącie próbuje dziewięć trójek $(p_*,o_*,\lambda)$
z listy `CHOICES` w skrypcie. W razie potrzeby łączy środki boków
i powtarza próbę na czterech mniejszych trójkątach. Wystarczają dwa
poziomy podziału.

Dla ustalonej trójki $r,q$ są afiniczne. Sprawdzamy ich granice
w wierzchołkach. Wszystkie wielomiany w $X,Y$ w (7)–(8) mają stopień
najwyżej cztery. Jak w 051, §5 wystarcza nieujemność 15 współczynników
Bernsteina każdego $T_i$ oraz różnicy stron (8), prawa minus lewa.
Dla każdego współczynnika odejmujemy od prawej strony największy wkład
$F_b$ na wierzchołkach wszystkich wielościanów (4). Następnie osobno
dla każdego przedziału na stronie $a$ dobieramy jedną dopuszczalną
$\alpha$ wspólną dla wszystkich współczynników i wierzchołków tego
wielościanu. Wierzchołki wystarczają przez liniowość w $(h,t,\beta)$.
Warunek $2\alpha+q\le r$ dla $\alpha>0$ sprawdzamy w wierzchołkach
trójkąta. Otrzymujemy kolejno 42, 45 i 39 trójkątów końcowych.

Uruchom `python -B -X utf8 paper/v4.0/data/054-dalsza-srednica/sprawdz.py`.
