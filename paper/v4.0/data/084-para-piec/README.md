# 084 · Para pięciokątów ogranicza obwody wszystkich pozostałych

Używamy [definicji 083](../083-wszystkie-pakowania/README.md).
Niech $n=5$, $2\nu\le T\le3\nu$, $p=3\nu-T$, $r=T-2\nu$.
Wtedy $T=2p+3r$, $\nu=p+r$. Osiągalna wartość z 083 to
$$
 4T+\frac{r^2}{8p+10r}
 =4T+\max_{0\le z\le1/10}\{2rz-(8p+10r)z^2\}.                 \tag{1}
$$

**Twierdzenie.** Jeżeli pakowanie nie używa niezgodnych trójek,
to (1) jest górną granicą $\kappa_{\rm P}$. Dla ogólnego pakowania
wystarczy jedno porównanie niezgodnej pary i niezgodnej trójki
w tej samej tabeli. Nie potrzeba nowych oszacowań czterech ani większej
liczby pięciokątów naraz.

## 1. Jeden parametr dla całej tabeli

Niech $D=1-s^2$ będzie średnicą ustalonej dopuszczalnej pseudometryki,
$Y_C$ obwodem i $Z_B=\sum_{C\in B}(Y_C-4)$.
Niech $8b$ będzie największą sumą obwodów niezgodnej pary wśród
podrodzin o dodatniej wadze pakowania i rozmiarze dwa. Jeśli nie ma
takiej pary, kładziemy $b=0$. Mamy $b\le1$
z [005](../005-nieparzyste/pieciokaty.md).
Ustalmy
$$
 a=\min(1/10,s,\sqrt{1-b}),\qquad \lambda=2a-2a^2.
$$
Szukamy oszacowań
$$
 Y_C-4\le\lambda,\qquad
 Z_B\le (m-2)\lambda-8a^2\quad(m=|B|).                          \tag{2}
$$
Żądamy drugiego oszacowania tylko dla podrodzin użytych w pakowaniu.
Zsumowanie z ich wagami i doliczenie niewykorzystanej pojemności
po $\lambda$ daje
$$
 \sum_C c_C(Y_C-4)\le(T-2\nu)\lambda-8\nu a^2
  =2ra-(8p+10r)a^2.
$$
Jest to wystarczające do (1).

Przy $m=2$ druga nierówność (2) wynika z wyboru $a$.
Gdy $a=1/10$, pierwsza wynika z $Y_C-4\le1/12$, a dla $m\ge3$
wystarcza $Z_B\le(m-2)/10$ z [083, §3](../083-wszystkie-pakowania/README.md).
Istotnie $0{,}18(m-2)-0{,}08\ge0{,}1(m-2)$.
Przy $s=0$ wszystkie $Y_C\le4$ z
[004, (1)](../004-rownosc/README.md) w granicy $z\to\infty$.
Przy $b=1$ również $s=0$, bo suma obu obwodów jest najwyżej $4+4D$.

Odtąd $0<a<1/10$. Niech
$$
 L=1/(2a)>5,\qquad \delta=s^2-a^2\ge0,\qquad
 M_c=\frac{a+a^2+c\delta}{D}.
$$
Pokażemy dla każdego pojedynczego pięciokąta, również spoza pary,
$$
  Y_C\le4D+DM_4=4+a-3a^2.                                      \tag{3}
$$
To implikuje obie nierówności (2) dla $m\ge4$, bo
$$
 (m-2)\lambda-8a^2-m(a-3a^2)=(m-4)(a+a^2)\ge0.
$$
Przy $\delta=0$ wystarczy [004, (1)](../004-rownosc/README.md) dla $z=L$.
Pozostaje przypadek $b>D$. Wtedy $a^2=1-b$ oraz $\delta=b-D$.

## 2. Położenie niezgodnej pary przy $b>D$

Z $b>99/100$ i [005](../005-nieparzyste/pieciokaty.md) wynika, że
para osiągająca $8b$ ma cztery wspólne wierzchołki. Tworzą $K_4$.
Każdy z czterech ma też krawędź do jednego z dwóch wierzchołków
prywatnych. Nazywamy te cztery krawędzie szprychami.
Niech $4w$ będzie łączną stratą szprych względem $4D$. Na sześciu
krawędziach $K_4$ suma wynosi $4(D+K)$, gdzie
$$
 K=2\delta+w,\qquad 0\le w\le a^2-\delta,\qquad
 0\le\delta\le a^2,\qquad s^2\le2a^2<1/50.                       \tag{4}
$$
Pierwsza równość wynika z $8b=4(D+K)+4D-4w$, a ograniczenie $K\le s^2$
z testu mas jednostkowych na $K_4$.

Wybieramy $P,Q$ ze zbioru wszystkich punktów, $d(P,Q)=D$.
W tym paragrafie odległości są w **skali pierwotnej**. Piszemy
$$
 \ell_i=\min\{d(i,P),d(i,Q)\},\quad
 t_i=D-\max\{d(i,P),d(i,Q)\},\quad h_i=\ell_i-t_i .
$$
Nadajemy punktowi barwę bliższego końca, przy remisie barwę $P$.
Z [005, (6)](../005-nieparzyste/README.md) i testu mas na trzech punktach
$$
 0\le h_i/D\le s/(1-s)<1/6,\qquad h_i/D\le2s\sqrt{\ell_i/D}.
$$
Dla dowolnych $i,j$ nierówność Ptolemeusza i uporządkowanie
dwóch składników dają
$$
 d(i,j)\le\frac{\ell_i\ell_j+(D-t_i)(D-t_j)}D
 \le D-t_i+\frac{\ell_i h_j}D.                                  \tag{5}
$$
Na szprysze $ij$, przy $z=\ell_i/D$, stąd
$$
 \tfrac56 z-2s\sqrt z\le4w/D
 \le\tfrac{200}{49}(2a^2-s^2).
$$
Ostatni znak korzysta z $D>49/50$. Używając
$2s\sqrt z\le(200/49)s^2+(49/200)z$, dostajemy
$(5/6-49/200)z\le4/49$, zatem $z<1/7$. Każdy z sześciu punktów
leży więc w odległości poniżej $D/7$ od bliższego końca. Każda
szprycha ma długość co najmniej $D-4w>2D/7$, więc łączy przeciwne
barwy. Wspólni sąsiedzi jednego prywatnego wierzchołka mają tę samą
barwę. Obie pary są różnobarwne względem siebie. W przeciwnym razie
suma w klice byłaby mniejsza niż $12D/7<4D$.

Oznaczmy przez $X$ i $Y$ powstałe pary w klice, przez $t$ średnią
z czterech strat $D-d(i,j)$ między $i\in X$, $j\in Y$. Niech
$$
 E=\tfrac12\sum_{i\in K_4}\ell_i,\qquad
 H=\tfrac12\sum_{i\in K_4}h_i .
$$
Dwie krawędzie wewnątrz $X,Y$ mają łączną długość $4(K+t)$.
Trójkąt przez bliższy koniec średnicy daje $E\ge2(K+t)$.
Stosując (5) do szprych z $i$ w klice i $j$ poza nią, dostajemy
$t_i\le D-d(i,j)+\ell_i/7$. Łącznie
$$
 \boxed{H\ge\tfrac67 E-2w\ge\tfrac{12}7(K+t)-2w.}               \tag{6}
$$

## 3. Mieszany test mas

Przez $\mathcal E(\lambda)$ oznaczamy sumę
$\sum_{i<j}\lambda_i\lambda_j d(i,j)$ dla mas $\lambda_i\ge0$.
Dla dwóch wektorów piszemy
$\langle u,v\rangle=\sum_{i,j}u_iv_jd(i,j)$.
Niech $A$ daje po jednostce masy na $P,Q$, a $B$ po połowie jednostki
na każdym wierzchołku $K_4$. Wtedy
$$
 \mathcal E(A)=D,\quad \mathcal E(B)=D+K,\quad
 \langle A,B\rangle=2D+H .
$$
Dla cyklu $C$ długości $2j+1$, $j\in\{1,2\}$, niech $U$ daje
po jednostce na każdej jego pozycji. Niech
$g_C=\langle A,U\rangle-Y_C-D\ge0$. Przez
[073, (1)](../073-dwa-wiersze/README.md), uśredniając po jednej pozycji
z $X$ i jednej z $Y$, mamy
$$
 \langle B,U\rangle\ge Y_C+D-2t.
$$
Nie zakładamy, że $C$ omija klikę, ani że jego punkty są różne.

Niech $x=L-j\ge3$. Używamy mas $U+(x/2)(A+B)$ zamiast $U+xA$.
Z [oszacowania Wang i in. w 004](../004-rownosc/README.md)
mamy $\mathcal E(U)\ge jY_C-j(j-1)D$.
Po rozwinięciu testu mas o sumie $2L+1$ otrzymujemy
$$
 \begin{aligned}
 (L+1/2)^2
 &\ge L\big(Y_C+(L+1-2j)D\big)+\tfrac x2g_C+G,\\
 G&=\tfrac{x^2}{4}(K+H)-xt .
 \end{aligned}                                                    \tag{7}
$$
Na mocy (6) i (4)
$$
 G\ge\frac{x^2}4\left(\frac{38}7\delta+\frac57w+
               \left(\frac{12}7-\frac4x\right)t\right)
 \ge \frac{19}{14}x^2\delta\ge L(L-3)\delta.
$$
Ostatni krok wystarczy sprawdzić dla $x=L-2$, gdyż
$19x^2/14-(x+2)(x-1)=5x^2/14-x+2>0$.
Korzystamy teraz z tożsamości
$$
 (L+1/2)^2-L(L+1)D=L(a+a^2+(L+1)\delta).
$$
Odejmowanie w (7) daje
$$
 \boxed{Y_C-2jD+\frac{L-j}{2L}g_C\le DM_4.}                     \tag{8}
$$
W szczególności (3) zachodzi. Przy $\delta=0$ dostajemy nawet
współczynnik $(L-j)/L$ z [004, (1)](../004-rownosc/README.md).
Dowodzi to twierdzenia dla pakowań bez trójek.

W (8) można wzmocnić $M_4$ do $M_{249/70}$. Wystarczy zachować
$G\ge19(L-2)^2\delta/14$. Przy $\delta$ zostaje współczynnik
$L+1-19(L-2)^2/(14L)$, malejący dla $L\ge5$ i równy $249/70$
przy $L=5$.

## 4. Pozostałe pytanie

Jeżeli $T=3\nu$, wystarcza już [083](../083-wszystkie-pakowania/README.md).
Gdy $T<3\nu$, pakowanie zawiera parę z dodatnią wagą.
Jedyny cel z (2) wymagający jeszcze dowodu brzmi
$$
   \sum_{C\in I}(Y_C-4)\le 2a-10a^2\quad\text{dla każdej
   niezgodnej trójki }I .                                        \tag{9}
$$
Równoważnie, po wprowadzeniu $e_C=Y_C/D-4$,
$\sum_{C\in I}e_C\le2M_6$. Przy naruszeniu (9) każdy $e_C$ byłby
większy niż $2(M_6-M_4)=4\delta/D$, na mocy (8).
Przez [019, (1) i §4](../019-piec/README.md) każdy cykl miałby
jedyną krawędź jednobarwną. Rzeczywiście $s^2\le1/50$,
$94s^2/9-23/72<0$ i $M_4<1/2$.
Zostaje dwanaście układów z [027](../027-trzy-pieciokaty/README.md).
W (9) punkt $a$ jest wyznaczony przez średnicę i najlepszą parę,
więc sprawdzamy jednocześnie co najwyżej pięć cykli. Przy $b\le D$
samą trójkę wystarczy zbadać z $a=s$.

Wynik (8) dotyczy także trójek dowolnych pozycji w tabeli.
Użycie ich jako pomocniczych wektorów mas nie wymaga założenia,
że graf zawiera dany trójkąt.
