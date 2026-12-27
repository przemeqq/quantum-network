# 068 · Dwie długości w jednym teście masy

## 1. Wynik

Stosujemy [założenia z 067](../067-cztery/README.md) o pakowaniu
cykli nieparzystych o wadze $b>0$ w grafie prostym o sumie wag $W$.
**Dla $3<W/b\le76/25$** mamy bez ograniczenia długości
$$
\boxed{\displaystyle \kappa_{\rm P}(G,w)\le W-b+\frac{b^2}{4(W-2b)}.} \tag{1}
$$
Równość wymaga i wystarcza, by istniał trójpodział o profilu
$(W-2b,b,b)$. Wtedy $\operatorname{MaxCut}(G,w)=W-b$ i każda
optymalna tabela na aktywnych wierzchołkach ma po utożsamieniu
odległości zerowych trzy punkty jak w 067. Przykłady z
[063, §3](../063-dlugosci/README.md) przy $3<h\le76/25$ i dowolnym
nieparzystym $m\ge5$ dają równość. Przy tych parametrach
[twierdzenie 23 Wang i in.](https://arxiv.org/html/2611.37796v1#Thmtheorem23)
dopuszczało w pakowaniu wyłącznie trójkąty.

## 2. Rozkład na pary

Ustalmy dopuszczalną tabelę $d$ o średnicy $D>0$ i niech
$s=\sqrt{1-D}$. Przy $D=0$
nierówność jest ścisła. Piszemy $p=d/D$ i odtąd wszystkie sumy
odległości liczymy w $p$. Niech
$$
z=W/b-2,\qquad M_z=\frac{(z+1)s^2+1/(4z)}{D},\qquad
H=\frac{s}{1-s},\qquad D(M_z-H)=\frac{(zs-1/2)^2}{z}.
$$
Cykl $C$ długości $2l+1$ o obwodzie $Y$ ma nadwyżkę $e_C=Y-2l\le1$.
Przez $a_C$ oznaczamy jego wagę podzieloną przez $b$.
Wystarczy oszacować $\sum_C a_C e_C\le M_z$, bo suma wag
niewykorzystanych w pakowaniu wnosi co najwyżej tyle samo do sumy
w skali $p$. W skali $d$ dostaniemy $bD(z+1+M_z)$, czyli prawą
stronę (1).

Załóżmy na razie tylko $1<z<2$. Z warunków na krawędziach mamy
$\sum_C 2a_C(l-1)\le z-1$. W pakowaniu jest więc trójkąt.
Wybierzmy spośród nich trójkąt $T$ o największej nadwyżce $e_T=X-2$,
gdzie $X$ jest jego obwodem. Dla każdej większej długości bierzemy
$$
r_l=\frac{z-1}{2(l-1)},\qquad 0<r_l<1/2 .
$$
Po zastąpieniu wszystkich trójkątów przez $T$ w średniej nadwyżek
dostajemy kombinację wypukłą wielkości
$$
e_T,\qquad (1-r_l)e_T+r_l e_C\quad (l\ge2). \tag{2}
$$
Współczynnik drugiego wyrażenia wynosi $a_C/r_l$.
Ich suma po cyklach z $l\ge2$ wynosi
$\sum_C 2a_C(l-1)/(z-1)\le1$, a resztę przypisujemy pierwszemu.
Z [004, (1)](../004-rownosc/README.md)
mamy $e_T\le M_z$. Ten sam test z parametrem $1/(2s)$ daje
$e_T\le H$ przy $0<s\le1/2$. Przy $s=0$ przechodzimy do granicy,
a przy $s>1/2$ wystarczy $e_T\le1$.

## 3. Wspólny test dla $T,C$

Piszemy $R=\sum_{i\in T,j\in C}p_{ij}$ oraz
$$
F=R-lX-Y+l-1 .
$$
Dla cyklu $C$ niech $S_C$ oznacza sumę po wszystkich nieuporządkowanych parach
pozycji w cyklu. Przy $p_{PQ}=1$ niech $g_C$ oznacza sumę wierszy
$P,Q$ na cyklu pomniejszoną o $Y+1$. Z lematu 10 i twierdzenia 11
[Wang i in.](https://arxiv.org/html/2611.37796v1#Thmtheorem10)
mamy $g_C\ge0$, $\Phi_C=S_C-lY+l(l-1)\ge0$. Dla $T$ analogicznie
$g_T\ge0$, $\Phi_T=0$.

Dla $0\le q\le 2r_l$ niech $K=1+(l-1)q$ i $e(q)=(1-q)e_T+qe_C$.
Kładziemy $1-q$ na każdej pozycji $T$, $q$ na każdej pozycji $C$
i po $z-K$ na $P,Q$. Masy w tym samym punkcie dodajemy.
Łączna masa wynosi $2z+1$. Po rozwinięciu testu masy w skali $p$
dostajemy
$$
\begin{aligned}
z(z+1+e(q)) &+ q^2\Phi_C + q(1-q)F\\
 &+(z-K)((1-q)g_T+q g_C)
 \ \le\ (z+1/2)^2/D=z(z+1+M_z). \tag{3}
\end{aligned}
$$
Istotnie, część bez dopełnienia w $P,Q$ ma wartość
$(1-q)^2 X+q^2 S_C+q(1-q)R$. Po odjęciu dwóch reszt zostaje
$K(K+1+e(q))$. Wkład dopełnienia poza wyrazami z $g$ to
$(z-K)(2K+1+e(q))+(z-K)^2$.

* Gdy $F\ge0$, stosujemy (3) przy $q=0,2r_l$ i uśredniamy.
  Daje to $e(r_l)\le M_z$. Przy równości **koniecznie**
  $e_T=M_z$.
* Dla samej nierówności wystarcza nawet $F+(l-1)g_T\ge0$.
  Stosujemy wtedy (3) przy $q=r_l$, bo $z-K=(l-1)r_l$.

Wyniki te obowiązują dla całego $1<z<2$.

## 4. Domknięcie zakresu $1<z\le26/25$

Przy $s\ge1/2$ mamy $M_z>1$ i obie nierówności są ścisłe.
Rozważmy najpierw $0\le s\le43/100$. Wtedy dla $l\ge2$ zachodzi
$$
D(e_C-H)\le\min\left(\frac{(ls-1/2)_+^2}{l},\,1-s-2s^2\right). \tag{4}
$$
Pierwsze oszacowanie daje [004, (1)](../004-rownosc/README.md)
z parametrem $\max(l,1/(2s))$, z granicą przy $s=0$.
Drugie wynika z $e_C\le1$.

Dla $s\le2/5$ pierwsza granica po podzieleniu przez $l-1$ wynosi
co najwyżej $s^2$, bo $(ls-1/2)_+\le(l-1)s$.
Dla $2/5\le s\le43/100$ i $l=2,3$ ten sam argument daje
$s^2(l-1)/l\le(43/100)^2\cdot2/3$. Przy $l\ge4$ druga granica
po podzieleniu przez $l-1$ to najwyżej $7/75$.
W obu przedziałach $[a,c]$ mamy więc
$$
D(e(r_l)-H)\le B/50
<\frac{(1/2-26c/25)^2}{26/25}\le D(M_z-H),
$$
gdzie kolejno $B=4/25$ oraz $B=(43/100)^2\cdot2/3$.

Pozostaje $43/100<s<1/2$. Teraz
$$
M_z\ge M_{26/25}(43/100)>151/200,
$$
bo $M_z$ rośnie z $s$, a przy $s=43/100$ maleje z $z$ aż do $26/25$.
Zapiszmy $x=1-e_T=3-X$ i $y=1-e_C=2l+1-Y$.
Jeżeli $x\ge1/4$, to
$$
e(r_l)\le1-(1-r_l)x\le 1-49/200=151/200<M_z.
$$
Gdy $y\ge x$, wystarcza $e(r_l)\le e_T\le M_z$.
W pozostałym przypadku $0\le y<x<1/4$. Każdy bok $uv$ cyklu
$C$ ma $1-p_{uv}\le y$. Z [069, §4](../069-dwa-cykle/README.md)
mamy $F\ge0$, więc działa §3.

## 5. Równość

Jeżeli pojawiła się równość w (1), to $e_T=M_z$.
W [004, §§2–3](../004-rownosc/README.md) stosujemy argument równości
tylko do $T$, dla którego $1<z$. Daje on $s=1/(2z)$, jedyną parę
średnicową w ilorazie i trzeci punkt $S$ w odległości $(1+s)/2$
od obu końców średnicy w skali $d$. Z [067, §2](../067-cztery/README.md)
wszystkie cykle mają teraz $e_C\le H=M_z$. Do równości w średniej
każdy cykl musi mieć jeden punkt $S$, a resztę na przemian $P,Q$.
Każda niewykorzystana waga łączy $P,Q$. Otrzymujemy profil z §1.
W drugą stronę działa [tabela trzech punktów](../002-cykl/README.md).
Cięcie oddzielające jeden koniec średnicy ma wagę $W-b$, a cykle
pakowania wymuszają stratę co najmniej $b$ w każdym cięciu.

[Sprawdzian](sprawdz.py) kontroluje rozwinięcie (3), granice
w przedziałach i przykłady równości. Wywołany w §4 lemat o znakach
ma osobny [sprawdzian](../069-dwa-cykle/sprawdz.py).
