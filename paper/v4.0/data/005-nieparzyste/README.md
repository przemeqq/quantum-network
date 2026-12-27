# 005 · H4 i H5 · Wspólny wzór dla cykli nieparzystych

**Aktualizacja.** Ograniczenie $n\ge403$ dotyczy tylko przedstawionego
tutaj dowodu (4). [Wynik końcowy 045](../045-wzor/README.md)
obejmuje wszystkie nieparzyste $n\ge5$ z wyjątkiem $(n,t)=(5,2)$,
dla którego luka wynosi $1/6$.

## Pytanie i odpowiedź

Graf prosty ma ustalony rozkład na $t$ cykli długości $n=2k+1\ge5$.
Nie współdzielą krawędzi. Wierzchołki mogą być wspólne. Oznaczmy $x=n-2$,
$U=n-1+1/(4x)$. Rozkład nazywamy **zgodnym**, gdy można nadać wszystkim
wierzchołkom barwy A, B, S tak, by każdy cykl miał dokładnie jeden S, a po jego
usunięciu barwy na pozostałej ścieżce zmieniały się naprzemiennie między A i B.
Niech $\beta$ będzie najmniejszą liczbą cykli, które trzeba pominąć, aby uzyskać
zgodność. Za każdy cykl utracony w tej definicji płacimy co najmniej

$$
\Delta=tU-\kappa_{\rm P}(G)\ \ge\ \frac{\beta}{400x}. \tag{3}
$$

Dla zgodnego rozkładu $\Delta=0$, co wynika z konstrukcji trzech punktów.
Dla niezgodnych rozkładów przy $t\ge2$ i nieparzystym $n\ge403$ uzyskujemy
dokładny wynik

$$
\boxed{\displaystyle
 \min_G\Delta=\frac{t}{4x}-\frac{(t-1)^2}{4(tx+1)}
 =\frac{2x+1}{4x^2}-\frac{(x+1)^2}{4x^2(tx+1)}.} \tag{4}
$$

Minimum nie zmienia się po ograniczeniu do grafów spójnych. Przy ustalonym $n$
poprawka do granicy po $t$ ma pierwszy wyraz $-(x+1)^2/(4x^3t)$.
Minimum po $t$ wypada dla dwóch cykli, gdzie wynosi
$1/(2x)-1/[4(2x+1)]\sim 3/(8n)$. Próg 403 jest warunkiem wystarczającym
użytym w dowodzie. Nie jest przewidywaną granicą prawdziwości wzoru.

Stosujemy [oznaczenia i oszacowania (1)–(2)](../004-rownosc/README.md)
dla obwodu $Y$, wspólnej średnicy $D=d(P,Q)$ i $g=R-Y-D$.
Punkty $P,Q$ są te same dla wszystkich cykli. Odległości bez jawnego
dzielenia przez $D$ pozostają w początkowej skali.

## 1. Zaokrąglanie w jednym cyklu

Niech $\delta=U-Y$. W (1) bierzemy $z=x$. Dla wektora mas
$w=\mathbf1_C+(k-1)(\mathbf1_P+\mathbf1_Q)$ o sumie $M=2x+1$ oznaczmy
luz testu przez $F(w)=M^2/4-\sum_{i<j} w_i w_jd_{ij}$. Mamy dokładnie
$F(w)+\Phi+(k-1)g=x\delta$. Wszystkie trzy składniki są nieujemne. Piszemy

$$
u_i=d(P,i)/D,\quad v_i=d(Q,i)/D,\quad h_i=u_i+v_i-1,\quad
J=\sum_i h_i=\frac{Y-(n-1)D+g}{D}.
$$

Gdy $J<1$, w losowaniu z (2) różnica prawdopodobieństw A i B to
$f_i=(v_i-u_i)/(1-h_i)$. Deterministycznie wybieramy bliższy koniec średnicy.
Remisy rozstrzygamy zawsze na rzecz A. Niech

$$
z_i=1-|f_i|,\qquad l_i=\min(u_i,v_i)=h_i+(1-h_i)z_i/2.
$$

Połóżmy $\epsilon=g/[D(1-J)]$. Jeśli $\epsilon<1/2$, to z (2) mamy
$E=\sum c_{ij}-1\le\epsilon$. Każda krawędź jednobarwna po wyborze bliższego
końca ma $c_{ij}=(1+f_if_j)/2\ge1/2$. Liczba takich krawędzi jest nieparzysta,
a trzy dałyby $E\ge1/2$. Jest więc dokładnie jedna, oznaczona $ab$.
Na ścieżce pozostałej po usunięciu krawędzi $ab$ oznaczmy zbiór wewnętrznych
wierzchołków przez $I$. Rozwinięcie iloczynów daje

$$
2E=2\sum_{i\in I}z_i-\sum_{ij\in C\setminus\{ab\}}z_i z_j+z_a z_b
\ge \tfrac12\sum_{i\in I}z_i+z_a z_b. \tag{5}
$$

Na dwóch skrajnych krawędziach ścieżki iloczyn ograniczamy przez czynnik
wewnętrzny, a na pozostałych przez średnią arytmetyczną czynników. Pierwszy
i ostatni wierzchołek wewnętrzny są różne. To uzasadnia nierówność.

## 2. Dowód (3) dla wszystkich nieparzystych długości od 5

Weźmy dowolną dopuszczalną tabelę z co najmniej jednym cyklem o
$\delta\le1/(400x)$. Wtedy $Y>0$, więc $D>0$.
Dla każdego takiego cyklu mamy $g\le1/400$.
W teście z punktu 1 zmieniamy masę w samym $P$ o $\pm1/10$.
Obie zmiany są dozwolone. Mamy
$F(w\pm a\mathbf1_P)=F(w)\pm a(M/2-(dw)_P)+a^2/4$.
Ponieważ $F(w)\le1/400$ i obie nowe wartości są nieujemne, otrzymujemy
$|(dw)_P-M/2|\le1/20$. To samo zachodzi w $Q$.
Dodanie i odjęcie wierszy daje

$$
|xD+Y+g-M|\le1/10,\qquad
\left|\sum_i(v_i-u_i)\right|\le 1/(10D).
$$

W szczególności $x(1-D)\le1/(4x)+g+1/10$. Podstawienie $x\ge3$ daje
$D>0.93$, $J<0.36$, $\epsilon<0.0043$. Ponieważ
$|f_i-(v_i-u_i)|\le h_i$, mamy $|\sum_i f_i|<0.47$.

Suma znaków po deterministycznym wyborze barw jest równa $1$ lub $-1$.
Z (5) otrzymujemy $\sum_{i\in I} z_i<0.0172$ i
$\min(z_a,z_b)<0.093$. Zatem większy z dwóch parametrów, oznaczony $z_c$,
spełnia $z_c>1-0.47-0.0172-0.093>0.41$.
Dla $i\ne c$ co najmniej jedna z dwóch krawędzi przy $c$ omija $i$.
Prawdopodobieństwo zgodnych barw na niej wynosi co najmniej $z_c/2$.
Drugi składnik w (2) daje zatem
$\sum_{i\ne c}h_i\le 2\epsilon/z_c<0.021$.

Wynika stąd $l_c>0.205$ oraz $l_i<0.068$ dla $i\ne c$. Nadajemy S dokładnie
tym wierzchołkom, dla których $l_i>1/8$. Pozostałe zachowują deterministyczne
barwy. Reguła jest wspólna dla wszystkich cykli. Na każdym z rozpatrywanych
cykli usuwa jeden koniec jedynej krawędzi jednobarwnej. Zatem co najmniej
$\beta$ cykli ma $\delta>1/(400x)$, co daje (3). Jeśli żaden cykl nie
spełniał progu, wniosek jest natychmiastowy.

## 3. Przygotowanie ostrej granicy

Niech $x\ge401$, $t\ge2$. Przypuśćmy dla sprzeczności, że na **niezgodnym**
rozkładzie suma obwodów przekracza

$$
T=t(n-1)+\frac{(t-1)^2}{4(tx+1)}.
$$

Połóżmy $s=\sqrt{1-D}$. Średni obwód przekracza
$n-1+1/[8(2x+1)]$, bo $(t-1)/t\ge1/2$ oraz $1/t\le1/2$.
W (1) podstawienie $z=k$ daje dla każdego cyklu
$Y\le n-1+1/(4k)-(k-1)s^2$. Stąd

$$
s^2<\frac{7x+3}{4(2x+1)(x^2-1)}<\frac1{x^2}.
$$

Deficyt każdego cyklu nie przekracza łącznego, więc
$\delta<(2x+1)/(4x^2)$. Z punktu 1 otrzymujemy

$$
g<\frac{2x+1}{2x(x-1)},\qquad
J\le\frac{(x+1)/x^2+1/(4x)+g}{D}<\frac{2.3}{x},
\qquad \epsilon<\frac{1.02}{x}.
$$

Dla dowolnego wierzchołka $i$ zachodzi

$$
0\le h_i\le l_i,\qquad h_i\le2s\sqrt{l_i(1-l_i+h_i)}\le2s\sqrt{l_i},
\qquad h_i\le\frac{s}{1-s}. \tag{6}
$$

Istotnie, po przeskalowaniu średnicy do 1 dla trzech punktów o pozostałych
odległościach $u,v>0$ bierzemy masy proporcjonalne do
$v(1+u-v),u(1+v-u),h$ na $P,Q,i$, gdzie $h=u+v-1$.
Po sprowadzeniu sumy mas do 1 energia $4\sum_{i<j}w_i w_j\bar d_{ij}$
wynosi $4uv/(4uv-h^2)$. Gdy $uv=0$, mamy $h=0$.
W pierwotnej skali $4Duv\le4uv-h^2$. Ostatnia nierówność w (6)
wynika z $2\sqrt{uv}\le u+v=1+h$.

Przyjmijmy teraz wspólny próg $\rho=1/25$. Z (5) i (6) każdy wierzchołek
poza jednym końcem $ab$ spełnia

$$
l_i\le \frac1{x-1}+\max\left(2\epsilon,\sqrt{\epsilon/2}\right)<\rho .
$$

Barwę S przyznajemy, gdy $l_i>\rho$. Każdy cykl jest więc jednego z dwóch
rodzajów. Ma wzór zgodny albo ma wyłącznie A i B oraz jedną krawędź
jednobarwną. Ten drugi rodzaj będziemy nazywać cyklem dwubarwnym. Jest ich
co najmniej jeden.

Niech

$$
L=\frac{tx+1}{t-1},\qquad B=(n-1)D,\qquad
R_*=(L+1)(1-D)+\frac1{4L}.
$$

Z (1) dla $z=L$ wynika $Y\le B+R_*$. Mamy
$R_*\ge s$ przez dopełnienie kwadratu oraz $tB+(t-1)R_*=T$.
Wystarczy więc zaoszczędzić jedną pełną premię $R_*$ w sumie oszacowań.

## 4. Koszt krawędzi

W rachunku lokalnym piszemy $\bar d=d/D$ oraz $v_i^*=1-l_i+h_i$ dla
dalszej z dwóch odległości do $P,Q$ po podzieleniu przez $D$.
Jeżeli $ij$ łączy A i B oraz $l_i\le\rho$, to

$$
1-\bar d_{ij}\ \ge\ (1-4s^2)l_i-h_i. \tag{7}
$$

Ptolemeusz daje $\bar d_{ij}\le v_i^* v_j^*+l_i l_j$.
Dla $l_j\le4s^2$ wystarczy $v_j^*\le1$.
W przeciwnym razie z (6) i $(\sqrt{l_j}-2s)^2\ge0$ dostajemy
$l_j-h_j\ge(l_j-4s^2)/2$. Używamy $v_i^*\ge1-l_i\ge2l_i$.
Jeżeli oba końce mają znaczenie, wykorzystamy też

$$
1-\bar d_{ij}\ge l_i+l_j-2l_i l_j-h_i-h_j. \tag{8}
$$

To ta sama nierówność po rozwinięciu z $h_i\le l_i$ i $h_j\le l_j$.

Na cyklu dwubarwnym z krawędzią jednobarwną $ab$ Ptolemeusz daje
$\bar d_{ab}\le l_a+l_b-2l_a l_b+l_a h_b+l_b h_a$.
Odejmujemy straty (7) na dwóch sąsiednich krawędziach. Otrzymujemy

$$
\frac{Y-B}{D}\le h_a+h_b+4s^2(l_a+l_b)-2l_a l_b+l_a h_b+l_b h_a
\le h_a+h_b+4s^2(l_a+l_b). \tag{9}
$$

Pierwsza granica w (9) jest co najwyżej $s/2$. W istocie dla
$u=\sqrt{l_a},v=\sqrt{l_b}$ mamy $u,v\le1/5$, więc $u+v\le 1/5+5uv$.
Z (6) pierwsza granica nie przekracza

$$
2s(1+\rho)(1/5+5uv)-2(uv)^2+8\rho s^2
\le 0.416s+13.84s^2\le s/2.
$$

Jeśli co najmniej dwa cykle są dwubarwne, oba mają $Y\le B+R_*/2$.
Razem z pozostałymi daje to wynik co najwyżej $T$.

## 5. Jeden cykl dwubarwny

Oba końce $a,b$ jego krawędzi jednobarwnej muszą należeć do innych cykli.
Gdyby którykolwiek był prywatny, wystarczyłoby nadać mu S, by usunąć konflikt.
Przypiszmy każdy koniec jednemu z pozostałych cykli, który go zawiera.
Niech $F$ będzie zbiorem przypisanym do pewnego cyklu o wzorze zgodnym.
Wystarczy udowodnić

$$
\frac{B+R_*-Y}{D}\ \ge\ \sum_{i\in F}(h_i+4s^2 l_i). \tag{10}
$$

Wtedy suma (10) pokrywa drugą granicę w (9), co znów daje wynik najwyżej $T$.

Niech $c$ będzie jedynym S w tym cyklu, a $U_c=\bar d(c,P)$ i
$V_c=\bar d(c,Q)$. Dla mas $L,L,1$ na $P,Q,c$ podzielmy luz testu masy
przez $LD$ i oznaczmy go przez

$$
E_c=\frac{1+L(1-D)+1/(4L)}D - U_c-V_c\ge0 .
$$

Dla wierzchołka $i\ne c$ na cyklu przenieśmy 8 jednostek masy z jego
bliższego końca średnicy $P_i$ do $i$. Jest to możliwe, bo $L\ge401$.
Zmiana energii $\sum_{i<j}w_i w_jd_{ij}$ podzielona przez $LD$ wynosi

$$
8h_i+\frac8L(\bar d(c,i)-\bar d(c,P_i))-\frac{64}{L}l_i\le E_c .
$$

Nierówność trójkąta daje

$$
h_i\le E_c/8+(9/L)l_i. \tag{11}
$$

Niech $N_c$ oznacza dwóch sąsiadów $c$ w tym cyklu. Są w różnych klasach.
Dla $i\in N_c$ niech $\nu_i=\bar d(c,P_i)$, a $\omega_i$ będzie drugą
odległością od $c$ do końca średnicy. Ponownie z Ptolemeusza

$$
\bar d(c,i)-\nu_i\le \nu_i h_i+(\omega_i-\nu_i)l_i. \tag{12}
$$

Lewa strona (10) to dokładnie $E_c$ plus straty $1-\bar d$ na ścieżce
po usunięciu $c$, pomniejszone o sumę dwóch lewych stron (12).
Każdemu $i\in N_c\cup F$ przypiszmy jedną krawędź tej ścieżki przy $i$.
Dla krawędzi użytej raz stosujemy (7). Gdy tej samej krawędzi użyto dwukrotnie,
stosujemy (8) i koszt $2l_i l_j$ przypisujemy końcowi spoza $N_c$. Taki
koniec istnieje, bo sąsiedzi $c$ nie są sąsiadami na ścieżce. Jego koszt
nie przekracza $2\rho$ razy jego własne $l$. W ten sposób sumę strat
ograniczyliśmy z dołu przez

$$
\sum_{i\in N_c\cup F}\left[(1-4s^2-2\rho\,\mathbf1_{i\notin N_c})l_i-h_i\right].
$$

Po odjęciu prawej strony (10) i zastosowaniu (12) pozostaje do sprawdzenia
nieujemność $E_c+\sum_i(\alpha_i l_i-\mu_i h_i)$, gdzie sumujemy po
$N_c\cup F$ i

$$
\begin{aligned}
\mu_i&=1+\mathbf1_{i\in N_c}\nu_i+\mathbf1_{i\in F},\\
\alpha_i&=1-4s^2-2\rho\,\mathbf1_{i\notin N_c}
-\mathbf1_{i\in N_c}(\omega_i-\nu_i)-4s^2\mathbf1_{i\in F}.
\end{aligned}
$$

Składniki z $\nu_i,\omega_i$ występują tylko u sąsiadów. Ponieważ
$U_c+V_c\le1+1/(x-1)$ z (6), $\min(U_c,V_c)>\rho$ oraz $|F|\le2$, mamy

$$
\sum_i\mu_i\le 4+1+1/(x-1)+2<8,\quad \mu_i\le3,
\quad \alpha_i\ge 2\rho-\frac1{x-1}-\frac8{x^2}>\frac{27}{x}.
$$

Ostatnią nierówność wystarczy sprawdzić przy $x=401$. Teraz (11) i
$L\ge x$ dają (10). Sprzeczność z przekroczeniem $T$ kończy dowód granicy.

## 6. Przykład osiągający $T$

Dla nieparzystego $n\ge7$ weźmy dwa cykle ze wspólnymi tylko wierzchołkami
$a,b,c,d$, w tej kolejności. Długości ścieżek między kolejnymi wspólnymi
wierzchołkami są następujące. Wszystkie wnętrza ścieżek są rozłączne.

| Cykl | $ab$ | $bc$ | $cd$ | $da$ |
|---|---:|---:|---:|---:|
| Pierwszy | 2 | $n-6$ | 2 | 2 |
| Drugi | 1 | $n-4$ | 1 | 2 |

Parzystości nie zgadzają się na $ab$ i $cd$. Gdyby S był wspólny, jeden
z tych dwóch odcinków omijałby go i wymuszał przeciwne warunki na barwy
swoich końców. Gdyby obie pozycje S były prywatne, każda zmieniałaby
wymaganą parzystość na jednym odcinku, bo jego końce po usunięciu S łączy
łuk dopełniający o przeciwnej parzystości. Aby skasować obie różnice, w drugim
cyklu jeden z odcinków $ab,cd$ musiałby mieć punkt wewnętrzny. Oba są
pojedynczymi krawędziami. To dowodzi niezgodności.

Połóżmy S we wnętrzu $ab$ na pierwszym cyklu i zastosujmy naprzemienne
barwy na pozostałej ścieżce. Na drugim cyklu da się wtedy zmieniać barwy
naprzemiennie z wyjątkiem krawędzi $cd$. Kolejne cykle dołączamy tylko w $a$
i na każdym umieszczamy jeden prywatny S. Liczby krawędzi między klasami
to $(tx+1,t-1,t-1)$. Pozostaje jedna krawędź jednobarwna. Wybór
$s=(t-1)/(2(tx+1))$ w [metryce trzech punktów](../002-cykl/README.md)
daje dokładnie $T$. W istocie $s<1/(2x)\le1/2$. Dla $a=tx+1$ i $b=t-1$
ten sam trójpodział daje granicę dolną dla wykładnika rangi przez
$U(a,b,b)=(2a+b)^2/(4a)=T$ z [Wang i in., (1.1) i (2.6)](https://arxiv.org/html/2611.37796v1#S2).

Konstrukcja działa już od $n=7$. Dowód jej optymalności powyżej używa
$n\ge403$. Dla $n=5$ opisujemy osobno [małe przypadki](pieciokaty.md).

## Sprawdzenie

Uruchom `python -B paper/v4.0/data/005-nieparzyste/check_odd.py`.
Program porównuje wszystkie $2n$ dopuszczalne wzory każdego z pierwszych
dwóch cykli na ich części wspólnej, sprawdza 720 konstrukcji do $n=101$,
12 dla $403\le n\le1001$, wszystkie sklejenia pary pięciokątów oraz 14
większych rodzin pięciokątów. [Charge.lean](Charge.lean) sprawdza
sumowanie obu przypadków z §4–5, wartość przykładu i minimum po $t$.
Nierówności lokalne pozostają w dowodzie pisemnym.
