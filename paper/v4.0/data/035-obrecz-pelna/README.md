# 035 · Wykluczenie wszystkich nieparzystych obręczy w sieci pięciokątów

**Twierdzenie.** Niech graf prosty ma ustalony rozkład na $t\ge3$ rozłącznych
krawędziowo pięciokątów. Jeśli dla dopuszczalnej pseudometryki suma obwodów
przekracza $T=4t+(t-1)^2/[4(3t+1)]$, to dla dowolnej średnicy i ustalonego
rozstrzygania remisów graf krawędzi jednobarwnych jest dwudzielny.
Barwę wyznacza bliższy koniec średnicy.

Dla $t=3$ wystarcza przypadek trójkąta z [027](../027-trzy-pieciokaty/README.md).
Dla $t\ge4$ trójkąty wyklucza [028](../028-obrecz/README.md).
Od $t=27$ działają dowody [026](../026-lokalizacja/README.md)
i [023](../023-koszty/README.md). Na nieparzystej obręczy wybór zachłanny
zostawia niepokrytą krawędź, bo w przeciwnym razie wybrane i niewybrane
końce występowałyby naprzemiennie. Dalsza sprzeczność w tych dowodach
wymaga tylko istnienia niepokrytej krawędzi.
Przy remisie odległości do obu końców są równe, więc formuły z 023 i 026
pozostają ważne przy dowolnym ustalonym wyborze dla danego punktu.

Pozostaje obręcz długości $m=2k+1$ przy $5\le m\le t\le26$.
Przeniesiemy masę do jednego sąsiada obręczy. Ptolemeusz pozwala
wykorzystać **cały wiersz odległości od końca krawędzi**. Nadwyżka
tego wiersza osłabia granicę dla sąsiada, ale zwiększa energię
pierwotnego testu. Rozliczamy ją raz po zsumowaniu wyników.

[Weryfikator](sprawdz.py) sprawdza [certyfikat](certyfikat.txt)
na liczbach całkowitych i ułamkach. Wystarcza biblioteka standardowa.

    python -B -X utf8 paper/v4.0/data/035-obrecz-pelna/sprawdz.py

## 1. Wielkości na obręczy

Niech $D=d(P,Q)$ będzie średnicą, $s=\sqrt{1-D}$, $p_{ij}=d(i,j)/D$,
$L=3+4/(t-1)$. Stosujemy oznaczenia z [028](../028-obrecz/README.md)
$$
 M_z=\frac{(z+1)s^2+1/(4z)}{D},\quad M=M_L,\quad
 e_C=Y_C/D-4,\quad g_C=\sum_{i\in C}h_i-e_C .
$$
Dla każdego punktu $i$ oznaczamy mniejszą i większą odległość do $P,Q$
w skali $p$ przez $\ell_i,w_i$. Kładziemy $h_i=\ell_i+w_i-1$,
$t_i=1-w_i=\ell_i-h_i$. Korzystamy z granic $0\le h_i\le H\le2/5$,
$\ell_i\le U=(1+H)/2$, gdzie $H\ge s/(1-s)$.
Wynika to z [testu trzech punktów 005, (6)](../005-nieparzyste/README.md).
Z [019](../019-piec/README.md) każdy pięciokąt ma jedną krawędź jednobarwną.
Na obręczy wszystkie wierzchołki mają tę samą barwę, którą nazwiemy $P$.

Sumy po $i$ i $ij$ poniżej biegną odpowiednio po wierzchołkach i krawędziach
obręczy. Używamy skali $1/k$ i zmiennych
$$
 u=\frac1k\sum_i\ell_i,\quad v=\frac1k\sum_i h_i,\quad
 R_{ij}=\ell_i+\ell_j-p_{ij},\quad R=\frac1k\sum_{ij}R_{ij},
 \qquad \beta=\frac{k+1}{2k},\quad\lambda=1-\frac{2\beta}L .
$$
Niech $\mathcal C$ będzie zbiorem $m$ pięciokątów odpowiadających
krawędziom obręczy. Z [004, (1)](../004-rownosc/README.md) i przekroczenia
$T$ mamy $0\le(z-2)g_C\le z(M_z-e_C)$ dla $z\ge2$ oraz $\sum_C e_C>(t-1)M$.
Wybierzmy stałą $O$ i górną granicę $G$ tak, by
$$
 0\le O\le\frac{t-m}k(M-\min_{z\ge2}M_z),\quad
 \frac1k\sum_{C\in\mathcal C} e_C>2M+O,\quad
 \frac1k\sum_{C\in\mathcal C}g_C\le G .
$$
Pierwszy warunek daje drugi przez ograniczenie $t-m$ pozostałych obwodów.
Dla $z>2$ można więc przyjąć $G=z((m/k)M_z-2M-O)/(z-2)$ lub większe.

Każdy pięciokąt z $\mathcal C$ zapisujemy jako $(i,J,y,Z,j)$.
Punkty $i,y,j$ mają barwę $P$. Dla każdego wystąpienia $J$ przy $i$,
w tym $Z$ przy $j$, piszemy
$$
 \xi=p_{iJ}-w_i,\quad b_J=1-p_{Jy},\quad C_J=[\xi-b_J]_+,\quad
 X=2(M-v)+R .
$$
Z Ptolemeusza jak w [024, (3)](../024-polowa/README.md) mamy
$\xi\le\ell_i\ell_J-w_i t_J\le\ell_i h_J$ i $b_J\ge[t_J-h_y\ell_J]_+$.
Suma obwodów i definicja $g_C$ dają
$$
 \frac1k\sum_J C_J>X+O,\qquad
 \frac1k\sum_{C\in\mathcal C}h_y
 \le G-R-\frac{1-U}{U}(X+O). \tag{1}
$$
Istotnie, $e_C=h_i+h_j-R_{ij}+\sum_{J\in C}(\xi-b_J)$,
a $h_J-\xi+b_J\ge C_J(1-U)/U$. W drugiej sumie środek $y$
liczymy raz na pięciokąt.

## 2. Test na obręczy i dwa ograniczenia momentów

Jak w [014, §3](../014-obrecz/README.md) w wierszu od $i$ liczymy obie
krawędzie przy $i$. Pozostałe $2k-2$ punkty parujemy wzdłuż obręczy.
Niech $R_i^*$ oznacza sumę $R_{ab}$ na tych $k+1$ krawędziach.
Z trójkątów wynika
$$
 \sum_j p_{ij}=ku+\ell_i-R_i^*+k\sigma_i,\qquad
 \sigma_i\ge0,\qquad \sum_i R_i^*=(k+1)kR .
$$
W sumie po $j$ występują wszystkie punkty obręczy.
Ostatnia równość wynika z symetrii obrotowej.

Dajemy masę 1 na każdym punkcie obręczy oraz $k(z-1)-1,kz$ w $P,Q$,
dla $z\ge2$. Po zsumowaniu wierszy i rozwinięciu energii jak w 014
zapas do granicy testu mas, po podzieleniu przez $k^2$, wynosi
$$
 z(M_z-v)+\beta R-\frac1{2k}\sum_i\sigma_i\ge0 .
$$
Dla $z=L$ oznaczmy
$$
 d_0=L(M-v)+\beta R,\qquad d=d_0-\frac1{2k}\sum_i\sigma_i,\qquad
 X=2d_0/L+\lambda R. \tag{2}
$$

Potrzebujemy jeszcze dwóch oszacowań
$$
 u\le\frac12+\frac v2+\frac R{1-H},\qquad
 \frac1k\sum_i\ell_i^2\ge
 \max\left(\frac{u^2}{m/k},(u-v/2)^2+\frac{v^2}{4(m/k)}-R\right). \tag{3}
$$
Niech $x_i=2\ell_i-h_i\in[0,1]$. Z Ptolemeusza
$2R_{ij}\ge x_ix_j-h_ih_j$.
Do pierwszej granicy wystarczy
$$
 \sum_i x_i-\sum_{ij}\frac{x_ix_j-\min(x_i,H)\min(x_j,H)}{1-H}\le k .
$$
Funkcja po lewej jest odcinkami afiniczna w każdej zmiennej. Wystarczą
wartości $0,H,1$. Bez jedynek wystarcza $mH\le k$, a przy samych jedynkach
teza jest natychmiastowa. W pozostałych przypadkach niech $b$ jedynek
tworzy $a$ bloków. Jest $b-a$ krawędzi 11. Każdy punkt o wartości $H$
przy jedynce daje wraz z kosztem krawędzi najwyżej zero. Niech $j$
będzie liczbą pozostałych punktów bez jedynki w sąsiedztwie, z pominięciem
samych jedynek. Lewa strona jest najwyżej $a-H(b-a)+Hj$.
Gdy $b\ge k+1$, z $j\le m-b-a$ otrzymujemy najwyżej $a+H(m-2b)\le k$.
Gdy $b\le k$, przynajmniej jedna przerwa między blokami ma długość co
najmniej dwa, więc $j\le m-b-a-1$. Dostajemy $a+2H(k-b)\le k$.

Pierwsza dolna granica drugiego momentu to nierówność Cauchy'ego.
Do drugiej używamy
$$
 \sum_i x_i^2+2\sum_{ij}x_i x_j\ge (\sum_i x_i)^2/k.
$$
Rzeczywiście, przy ustalonej sumie można połączyć masy dwóch sąsiadów
w jednym z nich bez zwiększenia lewej strony, bo zależność od podziału
jest afiniczna. Na zbiorze niezależnym pozostaje najwyżej $k$ mas.
Wystarczy nierówność Cauchy'ego. Teraz w $4\ell_i^2=(x_i+h_i)^2$
stosujemy $x_i\ge h_i$, $x_ix_j\le2R_{ij}+h_i h_j$ oraz
$2\sum_{ij}h_i h_j\le2\sum_i h_i^2$. Po użyciu Cauchy'ego dla $h_i$
dostajemy (3).

## 3. Jedno wystąpienie i jego wiersz

Ustalmy $J$ z $C_J>0$. Piszemy
$$
 l=\ell_i,\quad w=w_i,\quad z=t_J/\ell_J,\quad y'=h_y,\quad
 x=\xi/\ell_J=l-wz-e,\quad e\ge0 .
$$
Oba $l,\ell_J$ są dodatnie. Mamy
$$
 0<C_J/\ell_J\le l-wz-e-[z-y']_+,\qquad
 0\le z\le\frac{l+y'}{1+w},\qquad (1-z)\ell_J\le H. \tag{4}
$$
Niech $K_{jJ}=w_j-t_J-p_{jJ}$. W teście z (2) przenosimy $kr$
z $Q$ do $J$, gdzie $0\le r\le L$. Zmiana energii podzielona przez $k^2$
wynosi $\ell_J r(F-r)$, gdzie
$$
 F=L(1-z)-z-\frac1{k\ell_J}\sum_j K_{jJ}.
$$
Trójkąt daje $-K_{jJ}\le(1+z)\ell_J$, więc $F\le L+m/k\le2L$.
Wybór $r=[F]_+/2$ daje $d\ge\ell_J[F]_+^2/4$. Dla każdego $a\ge0$
i $f>0$ wynika stąd
$$
 f d/\ell_J\ge aF-a^2/f. \tag{5}
$$
Obliczamy dwie dolne granice $F$. Dla $j\ne i$ mamy
$K_{jJ}\le\ell_j h_J+h_j t_J$ z $p_{jJ}\ge w_j w_J-\ell_j\ell_J$.
Przy $i$ mamy równość $K_{iJ}=-\xi-t_J$. Stąd
$$
 F\ge L-u+2l/k-D_*z-e/k,\qquad D_*=L+1-u+v . \tag{6}
$$
Druga granica wynika z Ptolemeusza w postaci
$p_{iJ}w_j\le w p_{jJ}+p_{ij}\ell_J$.
Sumujemy po $j$ i wstawiamy wiersz z §2, pomijając $-R_i^*$.
Ponieważ $\sum_j w_j=kW$ dla $W=2+1/k-u+v$, otrzymujemy
$$
\begin{aligned}
 F&\ge L(1-z)+(1+1/k)z+(Wx-u-l/k-\sigma_i)/w\\
  &= L+\frac{(2-u+v)l-u}w-D_*z-(We+\sigma_i)/w . \tag{7}
\end{aligned}
$$
Obie granice mają ten sam współczynnik przy $z$.

## 4. Warunek wystarczający po sumowaniu

Dla każdego pola dobieramy trzy liczby $B,c,P_0\ge0$ i funkcję
$f(l,y')=Bl-cl^2+P_0y'$. W §5 sprawdzamy
$$
 C_J\le f(l,y')d+\sigma_i/(2L),\qquad f(l,y')\ge0 . \tag{8}
$$
Każdy punkt obręczy i pozycja środka w każdym pięciokącie pojawiają się
po dwa razy. Wspólny środek kilku cykli liczymy osobno w każdym. Niech
$$
 \mathcal B=Bu-\frac ck\sum_i\ell_i^2+\frac{P_0}k\sum_{C\in\mathcal C}h_y.
$$
Z (2) i (8) mamy
$$
 \frac1k\sum_J C_J\le 2\mathcal B d+2(d_0-d)/L .
$$
Przy $d_0=0$ mamy $d=\sigma_i=0$ i suma poprawek wynosi zero.
Dla $d_0>0$ wystarczy więc sprawdzić
$$
 \mathcal B\le\frac1L+\frac{\lambda R+O}{2d_0}. \tag{9}
$$
Wtedy lewa strona (1) w pierwszej nierówności wynosi najwyżej
$2d_0/L+\lambda R+O=X+O$. To sprzeczność.

## 5. Sprawdzenie warunku lokalnego

Niech $\bar u,\bar v$ będą górnymi granicami $u,v$, a $\underline v$
dolną granicą $v$. W (6) i pierwszym wierszu (7) zwiększamy $u$
do $\bar u$, co osłabia oba oszacowania dzięki $z\le1$ i $x>0$.
W dalszym rachunku przyjmujemy
$$
 D_*=L+1-\bar u+\bar v,\quad W=2+1/k-\bar u+\bar v,\quad
 A=L-\bar u+2l/k,\quad E=(2-\bar u+\underline v)l-\bar u+w(\bar u-2l/k).
$$
W (7) zwiększamy $D_*,W$ do podanych granic, a w dodatnim składniku
przy $l$ podstawiamy $\underline v$. Otrzymujemy
$$
 F\ge A-D_*z-e/k,\qquad
 F\ge A-D_*z+(E-We-\sigma_i)/w .
$$

Dzielimy $0\le l\le U$ na przedziały $[a,b]$. W jednym takim przedziale
oznaczmy
$$
\begin{gathered}
 w_0=\max(1/2,a,1-b),\qquad w_1=\min(1,1+H-a),\qquad
 A_0=L-\bar u+2a/k,\\
 E_0=\left[(2-\bar u+\underline v)a-\bar u+
 \min_{w_0\le t\le w_1}t(\bar u-2b/k)\right]_+ .
\end{gathered}
$$
Mamy $w_0\le w\le w_1$ i $E_0\le[E]_+$.
Litera certyfikatu podaje $p>0$. Niech
$$
 \beta_0=\min\left(\frac p{w_1},\frac{1/b-p/k}{W-w_0/k}\right),\qquad
 q(z)=\min\left(\beta_0,\frac{1-z}{2LHb}\right).
$$
Sprawdzamy $\beta_0\ge0$. Łączymy obie granice $F$ z wagami
$p-wq(z)$ i $wq(z)$. Gdy $E_0=0$, używamy tylko pierwszej z wagą $p$.
Po przemnożeniu przez $l$ mamy
$$
 plF\ge l(pA_0+q(z)E_0-pD_*z)-e-\frac{\sigma_i}{2L\ell_J}.
$$
Istotnie, $l[p/k+q(z)(W-w/k)]\le1$ oraz $lq(z)\ell_J\le1/(2L)$.
W (5) wybieramy $a=pl$. Po użyciu (4) do uzyskania (8) wystarczy
$$
 pA_0+q(z)E_0-pD_*z-1+\frac{w_0z+[z-y']_+}{b}
 \ \ge\ \frac{p^2}{B-cb+P_0y'/b}. \tag{10}
$$
Sprawdzamy dodatniość mianownika. Wtedy $f(l,y')/l$ jest co najmniej
tak duże jak ten mianownik. Dla $l=0$ albo $C_J=0$ wystarcza $f\ge0$.

**Cztery sprawdzenia.** Przy $0\le z\le y'$ lewa strona (10) jest
wklęsła w $z$. Wystarczy $z=y'$ oraz $z=0$, przy czym ten drugi przypadek
jest najtrudniejszy dla $y'=0$. Dla $z\ge y'$ sprawdzamy $z=y'$
oraz $z=Z=(b+y')/(1+w_0)$ na mocy (4). W tym ostatnim punkcie
$(w_0z+z-y')/b=1$. Jeśli $Z<y'$, drugiego zakresu nie ma, ale nadal
można sprawdzić wyrażenie z tym podstawieniem. Obie różnice stron
po podstawieniu $z=y'$ oraz $z=Z$ są wklęsłe w $y'$. Wystarczą zatem
$y'=0,H$. W pierwszym podstawieniu można dodatkowo zastąpić
$q(y')$ przez $q(H)$.

## 6. Sprawdzenie pól i format certyfikatu

Stałe w certyfikacie dobraliśmy numerycznie. Dla każdego pola
przeszukaliśmy siatkę wartości $c,P_0$. Na każdym przedziale $l$
wybraliśmy literę dającą możliwie małą wymaganą wartość $B$ w (10).
Największą z tych wartości zaokrągliliśmy w górę i sprawdziliśmy (9).
Gdy sprawdzenie się nie powiodło, dzieliliśmy pole lub przedział $s$.
W dowodzie wystarcza weryfikacja zapisanych podziałów i stałych.

Skrypt przechodzi przez wszystkie 132 pary $(t,k)$ w podanym zakresie.
Oczekuje nagłówka z odpowiednią parą, a po ostatniej parze sprawdza,
że nie zostały żadne wiersze.

Z [019, §2](../019-piec/README.md) mamy $0.01<s<0.28$, bo średnia
przekracza $4+1/[L(L+1)]$, a nadwyżka nad 4 jest najwyżej
$\min(s,1/8-s^2)$ w potrzebnych zakresach. Zaczynamy od tego przedziału.
Wiersz „s” dzieli bieżący przedział na połowy. Wiersz „z” z liczbą
wymierną $z>2$ kończy jego podział. Dla przedziału $[a,b]$ przyjmujemy
$$
 H=b/(1-b),\qquad U=(1+H)/2,\qquad
 M^-=M_L(a),\qquad M^+=M_L(b).
$$
Tutaj $M_z(s)$ oznacza funkcję z §1. Liczymy $O$ przy wartości $s$
najbliższej $1/(2L)$, bo $\gamma=M-\min_{z\ge2}M_z$ jest tam najmniejsza.
Rzeczywiście, minimum po $z$ wypada w $z=\max(2,1/(2s))$, a dla
$s\le1/4$ mamy $\gamma=(2Ls-1)^2/(4LD)$. Powyżej $1/4$ różnica rośnie.
Wzór z §1 na $G$ przy ustalonym $z$ jest ilorazem funkcji afinicznych
w $s^2$ z dodatnim mianownikiem. Bierzemy większą wartość na końcach.

**Prostokąty.** Początkowo $0\le R\le G$ i $0\le v\le M^++\beta G/L$
z (1) i (2). Przy $R_0\le R\le R_1$ zawężamy zakres
$\underline v\le v\le\bar v$ na podstawie (1) i testu z §2 przy
$z=L$ oraz $z_*=\max(2,1/(2b))$. Używamy
$$
 M^-+\frac12\left(R_0+O-\frac{U(G-R_0)}{1-U}\right)
 \le v\le\min\left(M^++\frac{\beta R_1}L,\ M_{z_*}(b)+\frac{\beta R_1}2\right).
$$
Następnie z (1)–(3) bierzemy
$$
\begin{aligned}
 \bar u&=\tfrac12+\bar v/2+R_1/(1-H),\qquad
 d^+=L(M^+-\underline v)+\beta R_1,\\
 Y&=G-R_0-\frac{1-U}U\left(\max(\lambda R_0,2(M^--\bar v)+R_0)+O\right).
\end{aligned}
$$
Są to górne granice $u,d_0$ i sumy wysokości środków podzielonej przez
$k$. Odrzucamy puste pola i ujemne granice. We wszystkich pozostałych
polach skrypt potwierdza $d^+>0$.

Wiersz z minusem oznacza podział na połowy dłuższego boku w skali
$(2R,v)$, przy remisie dzielimy $v$. Przy podziale $R$ zaczynamy
od niższej połowy, przy podziale $v$ od wyższej.
Wiersz z $B,c,P_0$ i słowem zamyka pole.
Do (9) wystarczy górna granica
$$
 \mathcal B\le\frac1L+\frac{\lambda R_0+O}{2d^+}.
$$
Działa też przy $d_0=0$, bo wtedy $d=0$ i z (8) suma poprawek wynosi zero.
Ze wzorów (1) i (3) ograniczamy $\mathcal B$ z góry przez $P_0Y$
powiększone o mniejsze z maksimów funkcji
$$
 Bx-c\left([x-\bar v/2]_+^2+\frac{\underline v^2}{4(m/k)}-R_1\right),
 \qquad Bx-\frac{cx^2}{m/k}
$$
na $0\le x\le\bar u$. Wystarczą wierzchołki parabol ograniczone do
przedziału, a dla $c=0$ prawy koniec.

**Sprawdzenie słowa.** Słowo o $N$ literach dzieli zakres $l$ na
$N$ równych przedziałów. Kolejne litery alfabetu od „A” do „Z”,
następnie od „a” do „k”, oznaczają $p=0.23,0.26,\ldots,1.31$.
Funkcja „lokalnie” stosuje skalę $10^7$ i zaokrągla w bezpieczną stronę.
Powiększa $H,\bar u,\bar v,c$ i krok przedziału, zmniejsza
$\underline v,B,P_0$. Używa dolnej granicy $L$ przy $A_0$, górnej
przy $D_*$ i w ograniczeniu na $q$. Zwiększanie $\bar u$ jest dozwolone
przed rozdzieleniem (6) i (7) na składniki. Do $E_0$ trafia dolna granica.
Skrypt zaokrągla $Z$ w górę, a $\beta_0,q$ oraz obie strony po lewej
w testach końcowych w dół. Po przemnożeniu przez dodatnią dolną granicę
mianownika w (10) porównuje liczby całkowite. Sprawdzenie obejmuje 9981
pól z dołączonymi słowami. To kończy dowód.
