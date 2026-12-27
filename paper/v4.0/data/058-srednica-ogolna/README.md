# 058 · Dłuższe cykle przy mniejszej średnicy

Niech $D=1-s^2$ będzie średnicą dopuszczalnej pseudometryki
z [045](../045-wzor/README.md). Dla każdego cyklu nieparzystego długości
$m$ o obwodzie $Y_C$ mamy
$$
\boxed{\displaystyle e=Y_C/D-(m-1)\le M_z(s)=
\frac{(z+1)s^2+1/(4z)}{1-s^2}}
$$
w każdym z poniższych zakresów.

| Dolna granica $z$ | Górna granica $s$ |
|---:|---:|
| 2.5 | 0.310 |
| 2.82 | 0.325 |
| 2.93 | 0.335 |
| 3.25 | 0.345 |
| 3.48 | 0.360 |
| 3.85 | 0.370 |
| 3.96 | 0.374 |
| 4 | 0.381 |

Rozszerzamy [054](../054-dalsza-srednica/README.md), skąd mamy wynik
do $s=.287$. Przy $s\ge.287$ funkcja $M_z(s)$ rośnie względem $z\ge2$.
Sprawdzamy kolejne przedziały $s_-\le s\le s_+$ dla $z$ z tabeli.
Niektóre wiersze dzielimy na krótsze przedziały przy tym samym $z$.
Oznaczmy
$$
\kappa=s^2/D,\quad H=s_+/(1-s_+),\quad U=(1+H)/2,\quad
C=4s_+^2/(1-s_+^2),\quad M_0=M_z(s_-),\quad M=M_z(s_+).
$$

## 1. Krawędź jednobarwna

Używamy skali $p=d/D$ i oznaczeń z 054. Dla trójkąta stosujemy
[004, (1)](../004-rownosc/README.md). Przyjmijmy teraz $m\ge5$
oraz $e>M_z(s)$. Na krawędzi jednobarwnej $ij$ test mas $3/2,3/2,1,1$
na $P,Q,i,j$ i Ptolemeusz dają
$$
\frac32(h_i+h_j)\le\frac{25}4\kappa+1-p_{ij},\qquad
p_{ij}\le\frac12\left(1+\frac{h_i+h_j}{2}\right)^2
\le f_\kappa(p_{ij}),\qquad
f_k(v)=\frac12\left(1+\frac{25k/4+1-v}{3}\right)^2 .
$$
Dla $v=(2+M_z(s))/3$ sprawdzamy $v<1$ i $f_\kappa(v)<v$ na końcach
przedziału $\kappa$, co wystarcza przez afiniczność $v$ i wypukłość
$f_\kappa(v)$ względem $\kappa$. Ponieważ $f_\kappa$ maleje na $[0,1]$,
każda taka krawędź ma $p_{ij}<v$. Trzy dałyby w sumie straty
większe od $1-M_z(s)$. Pozostaje dokładnie jedna krawędź jednobarwna $ab$.

Jak w 054, §§1–2 mamy $X=\ell_a\ge Y=\ell_b$,
$R=X+Y-p_{ab}\ge Yt_a+Xt_b$. Obowiązują (1)–(4) z 054 z naszymi
$H,U,C,M$. W szczególności po stronie $i$ bierzemy $x=\ell_i$,
$y$ jest drugą z liczb $X,Y$. Przy sąsiedzie $J$ używamy trójki
$(h,t,\beta)$ z 054, (4) dla $l\le h+t\le u$, a $\xi=p_{iJ}-w_i$.
Gdy $\xi\le\beta$, w miejsce $h,t,\beta,\xi$ podstawiamy zera.
Zawsze
$$
M_0<e\le p_{ab}=X+Y-R,\qquad
e\le h_i+y-R+xh,\qquad \xi\le xh-(w_i-x)t. \tag{1}
$$
Oszacowanie przez $h_i+y-R+xh$ wynika z 054, (1), gdyż po przeciwnej
stronie $\xi$ jest najwyżej równa $t$ końca krawędzi $ab$.

## 2. Trzy dolne granice na $w_i-x$

W każdym teście wybieramy jedną z poniższych liczb $d_i$.
Wtedy $\xi\le xh-d_i t$.

* Wariant 0 stosuje $d_i=[1-2x]_+$ jak w 054.
* Wariant 1 stosuje $d_i=1-2x+J(x,y)-K(x,y)\min(H,u)$, gdzie
  $$
  J(x,y)=M_0-y+\frac{y(x+y-M_0)}{1+U},\qquad
  K(x,y)=x\left(1-\frac y{1+U}\right).
  $$
  Z (1) i $R\ge y(x-h_i)$ mamy
  $$
  h_i\ge M_0-y-xh+\frac{y(x+y+xh-M_0)}{1+y}
  \ge J(x,y)-K(x,y)h. \tag{2}
  $$
  Korzystamy z $x+y>M_0$ oraz $h\le\min(H,u)$. Symbol $J(x,y)$
  oznacza tu funkcję dwóch liczb, a samo $J$ nadal oznacza sąsiada.
* Wariant 2 stosuje $d_i=1-2x+h_*$. Na danym trójkącie parametrów
  $X,Y$ niech $x_*$ będzie minimum $x$, a $y^*$ maksimum $y$.
  Bierzemy $P_*\in[M_0,1]$ z $f_{C/4}(P_*)\le P_*$, zatem
  $p_{ab}\le P_*$. Dla $W_*\le2\sqrt{2M_0}-2$ oraz $\delta=P_*-M_0$
  kładziemy
  $$
  h_*=\max\left(0,W_*-y^*,
  \frac{x_*(1-C)-(1+x_*)\delta}{1-x_*}\right).
  $$
  Rzeczywiście $h_a+h_b\ge W_*$ z §1. Na rzeczywistej krawędzi $iJ$
  mamy $1-p_{iJ}\le p_{ab}-e\le\delta$, więc $h_i+h_J\le C+\delta$
  z testu mas jednostkowych na $P,Q,i,J$. Ptolemeusz daje
  $x-h_i=t_i\le\delta+xh_J\le\delta+x(C+\delta-h_i)$.
  Zatem $(1-x)h_i\ge x(1-C)-(1+x)\delta$.
  Jeśli wyrażenie z $x_*$ w maksimum jest dodatnie, jego licznik
  rośnie, a mianownik maleje względem $x$. To uzasadnia $h_i\ge h_*$.

## 3. Przeniesienia mas

Zaczynamy od mas $z-1,z,1,1$ na $P,Q,a,b$. Jak w 054, §3 przenosimy
z $Q$ po stronie $a$ masę $r=p_*X$ i po stronie $b$ masę $q=o_*Y$,
tylko na stronach z $\xi>\beta$. Używamy oszacowania 054, (5) z wagą
$0\le\lambda\le1$. Przy $b$ zamieniamy $r,q$ i zastępujemy
$\lambda$ przez $1-\lambda$. Wystarczą warunki
$$
r,q\ge0,\quad r+q\le z,\quad \lambda r\le1,\quad (1-\lambda)q\le1.
$$
Ostatnie dwa gwarantują właściwe znaki przy składnikach $K_{bJ},K_{aV}$
w dowodzie 054, (5). Przy jednej używanej stronie rozumowanie z 054
o formalnym dodaniu drugiej pozostaje w mocy.

Poniżej bez zamiany liter bierzemy dane strony $a$. Możemy przenieść
masę $\alpha$ z $P$ do $J'$ jak w 054, §3. Wybieramy $\alpha=0$
lub dodatnią wartość spełniającą
$$
c=z-1-\alpha-q\ge0,\qquad c[1/u-2]_+\ge1+\alpha-r.
$$
Wtedy do 054, (5) dodajemy
$$
G_1=\alpha\left[(c/u+r)(t-\beta)-2Y\right]. \tag{3}
$$
Istotnie, gdy $t>\beta$ i strona jest używana, z Ptolemeusza
$$
t-\beta\le (h+t)\left(h'-[1/u-2]_+t'\right),
$$
bo $w_J/(h+t)-1\ge[1/u-2]_+$, gdzie $h'=h_{J'}$, $t'=t_{J'}$.
W rachunku 054 po zachowaniu $z$ zamiast 2 mamy
$c h'-(1+\alpha-r)t'\ge c(t-\beta)/u$. Gdy $t\le\beta$ lub strona
jest nieużywana, nie przenosimy tej masy i $G_1\le0$.

Na koniec przenosimy z $P$ do $a$ masę $\gamma\ge0$,
$\alpha+\gamma\le z-1$. Niech $h_V$ będzie zmienną $h$ po stronie $b$,
równą zeru przy stronie nieużywanej. Wybieramy $B_*=2X-1$ albo
$B_*=J(X,Y)-K(X,Y)h$ z (2). Przyrost energii jest co najmniej
$$
G_2=\gamma\left[zB_*-2X-Y+M_0-\gamma X+rt-qh_V-2\alpha X\right].
\tag{4}
$$
W pierwotnym teście samo to przeniesienie daje
$\gamma(zh_a-X-R-\gamma X)$, przy czym $R\le X+Y-M_0$.
Wyraz mieszany z masą $r$ wnosi $\gamma r(t+\xi)\ge\gamma rt$.
Z masą $q$ mamy $-\gamma qK_{aV}\ge-\gamma qh_V$.
Z masą $\alpha$ koszt wynosi najwyżej
$\gamma\alpha R_{aJ'}\le2\gamma\alpha X$ z trójkąta.

## 4. Końcowa nierówność

Używamy jednego z dwóch zestawów $(N,B,m_b)$, które dają
$(z-1)NR\ge B+m_b\xi_b$. Są to
$$
\begin{aligned}
&(1+Y/z,\ (z-1)Y[X+Y-M]_+,\ (z-1)(X-Y)),\\
&(1,\ (z-1)Y(X-H),\ (z-1)X).
\end{aligned}
$$
Pierwszy wynika z 054, (2), a drugi z $t_a\ge X-H$ i $t_b\ge\xi_b$.
Jak w 054, (7) stosujemy $m_a=0$, a w definicji $B_i$ zastępujemy
$[1-2x]_+$ przez $d_i$. Przy $T_i\ge0$ z 054, (3) wystarczy wykazać
$$
F_a+F_b-N(G_1+G_2)\le B. \tag{5}
$$

[Skrypt](sprawdz.py) używa wyłącznie ułamków i liczb całkowitych.
W każdym przedziale sprawdza rachunek z §1 na obu końcach.
Wyznacza $P_*$ przez bisekcję i sprawdza nierówność definiującą tę liczbę.
Wartość $\sqrt{2M_0}$ zaokrągla w dół do siedmiu miejsc po przecinku.
Obszar $0\le Y\le X\le U$ dzieli prostymi $X=1/2$, $Y=1/2$, $X+Y=M$
i każdy otrzymany wielokąt dzieli na trójkąty. Przedziały $[l,u]$
ustala funkcja `layers`. Dla ustalonych wariantów (5) jest afiniczna
w zmiennych obu wielościanów 054, (4). Stopień każdego wielomianu
w $X,Y$ wynosi najwyżej pięć. Sprawdzamy nieujemność 21 współczynników
Bernsteina $T_a,T_b$ oraz prawej strony (5) minus lewa jak w 051, §5,
z rzędem różnic skończonych pięć. Tak jak w 054 wybór $\alpha$ jest
wspólny dla całego przedziału po stronie $a$ i wszystkich współczynników
na danym trójkącie.

Wiersze `ROWS` podają $z,s_+,s_-$ oraz zapis drzewa w kolejności
od korzenia. Znak `-` dzieli trójkąt na cztery przez połączenie
środków boków. Znak `.` kończy gałąź przy $X+Y\le M_0$ z (1).
Litera wskazuje parametry testu w `PARAMS`. Każdy wpis jest weryfikowany.

Uruchom `python -B -X utf8 paper/v4.0/data/058-srednica-ogolna/sprawdz.py`.
