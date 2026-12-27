# 086 · Trzy pięciokąty przy $5\le L\le7$

**Twierdzenie.** W sytuacji [084](../084-para-piec/README.md)
przy $1/14\le a\le1/10$ zachodzi (9) z tamtej pracy.
Przypadek $a=1/10$ wynika już z 083.
Dowód niżej dopuszcza też $a=1/10$ przy $s^2\le2a^2$ i przy
założeniach geometrycznych z 084, §§2–3.

## 1. Współrzędne

Załóżmy, że wybrana niezgodna trójka narusza (9).
Korzystamy z parametrów $a$, $D=1-s^2$, $\delta=s^2-a^2$
oraz $L=1/(2a)$ z 084. Wszystkie odległości poniżej są
znormalizowane przez $D$, czyli $p_{ij}=d(i,j)/D$.
Wprowadzamy zmienne
$$
 d_0=\delta/D,\quad N=Ld_0,\quad M=M_6=(a+a^2)/D+6d_0,\quad
 k=s^2/D,\quad H=167/1000,\quad U=(1+H)/2.
$$
W [sprawdzianie](sprawdz.py) zmienną $d_0$ oznacza kod D.
Dla punktu $i$ niech $P_i$ będzie bliższym końcem średnicy
$P,Q$ i $Q_i$ drugim, z ustalonym wyborem przy remisie.
Piszemy
$$
 \ell_i=p_{iP_i},\quad t_i=1-p_{iQ_i},\quad
 h_i=\ell_i-t_i,\quad x_i=\ell_i+t_i .
$$
Mamy $0\le h_i\le\min(H,M-2d_0)$ z $s<1/7$ i [084, (8)](../084-para-piec/README.md)
dla trójkąta $P,Q,i$. Ponadto $0\le x_i\le1$, $\ell_i\le U$.

Na mocy 084 każdy z cykli ma jedną krawędź jednobarwną
i $e_C=\sum_{ij\in C}p_{ij}-4>0$. Naruszenie oznacza
$$
   \sum_C e_C-2M>0.                                              \tag{1}
$$
Pozostają dokładnie układy z [027, §1](../027-trzy-pieciokaty/README.md).
Stamtąd bierzemy rozkład na cykle, barwy, porządek $x_i$
i niepusty zbiór pozycji wyróżnionych $S$. Wystarczy zachować
wskazane utożsamienia. Pozostałe mogą wystąpić jako odległości zero.
Dla każdego układu rozpatrujemy $L\in[A,B]$ o końcach $5,6,7$,
z dodatkowym podziałem przy $13/2$ dla trójkąta krawędzi jednobarwnych.

## 2. Nierówności dla całego przedziału

Niech $\theta=L-A$, $V=\theta M$, $z_i=\theta h_i$.
Z $(2L-1)(M-6d_0)=1+d_0$, $0\le\delta\le a^2$ i $D\ge49/50$ mamy
$$
 \begin{aligned}
 V&=1/2+(1/2-A)M-5d_0/2+6N,\\
 0&\le M\le174/1000,\quad
 0\le d_0\le11/1000,\quad Ad_0\le N\le Bd_0,\quad N\le6/100,\\
 2N+7d_0&\le M,\qquad
 k=d_0+\frac{M-6d_0}{2L+1}\le\widehat k=d_0+\frac{M-6d_0}{2A+1}.
 \end{aligned}                                                    \tag{2}
$$
Dla $N$ używamy $La^2=a/2$. Granice dolne i górne iloczynów
$V,z_i,V-z_i$ bierzemy z $0\le\theta\le B-A\le1$ przy
$M,h_i,M-h_i\ge0$. W szczególności $0\le z_i\le1$.
To uzasadnia wiersze z kodami min, max, Nh, Nl, dM, Vl, Vh,
zl, zh, vl, vh.

### 2.1. Test przesunięty

Niech $u_i\ge0$ mają sumę $2A+1$. Dodajmy po $\theta$ do $P,Q$.
W skali $p$ test mas ma po prawej stronie
$$
 (L+1/2)^2(1+k)=L(L+1)+LM+L(L-5)d_0.
$$
Wzrost energii po lewej wynosi $\theta(2A+1)+\theta^2+\sum_i u_i z_i$.
Ponieważ $(L-A)(L-B)\le0$, dostajemy
$$
 \sum_{i<j}u_i u_j p_{ij}+\sum_i u_i z_i
  \le A(A+1)+AM+V+(A+B-5)N-ABd_0.                              \tag{3}
$$
Kod m normalizuje masy do sumy $2A+1$. Kod aM używa zwykłego
testu mas dla sumy 1 w skali $p$, z prawą stroną $(1+\widehat k)/4$.

### 2.2. Test mieszany

Dla listy $C$ długości $2j+1$, $j=1,2$, oznaczmy
$e_C=\sum_{uv\in C}p_{uv}-2j$, $g_C=\sum_{i\in C}h_i-e_C\ge0$.
Wybieramy $f=0$ albo
$$
 2/9\le f\le 1-\frac7{6(A-j)},\qquad
 \beta=(1-f)(1-j/A),\quad c_f=2f^2+\frac{24}7 f(1-f).
$$
Dla $f=0$ przyjmujemy te same definicje $\beta,c_f$.
Twierdzimy, że
$$
 e_C+\beta g_C-M+(c_f-1)N+
   \left(5+c_f(j^2/B-2j)\right)d_0\le0.                         \tag{4}
$$
Dla $f=0$ wystarczy [004, (1)](../004-rownosc/README.md)
przy parametrze $L$. Przy $\delta=0$ ten sam wzór daje wynik dla
wszystkich $f$ przez $g_C\ge0$. Dla $\delta>0$ i $f>0$ stosujemy
[084, §3](../084-para-piec/README.md). Oznaczmy tu wektory mas
z 084 przez $A_0,B_0$. Dla $x=L-j$ zastępujemy $xA_0$ przez
$x((1-f)A_0+fB_0)$. W skali pierwotnej zamiast $G$ z (7) w 084
otrzymujemy
$$
 G_f=x^2[f^2 K+f(1-f)H_K]-2fxt .
$$
Tutaj $H_K$ oznacza wielkość $H$ z (6) w 084, a $K=2\delta+w$.
Po jej oszacowaniu od dołu współczynniki przy $w,t$ w $G_f/x^2$
wynoszą co najmniej
$$
 f^2-\tfrac27 f(1-f),\qquad f\left[\tfrac{12}7(1-f)-2/x\right].
$$
Oba są nieujemne przez wybór $f$. Zatem $G_f\ge c_f x^2\delta$.
Po podzieleniu testu przez $LD$ mamy
$$
 e_C+(1-f)(1-j/L)g_C
 \le M+(L-5)d_0-c_f(L-2j+j^2/L)d_0.
$$
Bierzemy $A$ w dolnej granicy współczynnika przy $g_C$
i $1/L\ge1/B$ w ostatnim wyrazie. Jest to (4).
Kod mix zawiera licznik i mianownik $f$, a mix0 oznacza $f=0$.
Typ 1 bierze trójkąt $i,P,Q$, typ 2 bierze dwa wskazane punkty
i jeden z $P,Q$, a typ 5 bierze pięciokąt z układu.

### 2.3. Inne wiersze

Kod g jest testem z 004 dla podanego $z\ge2$,
$$
 2e_C+(z-2)\sum_{i\in C}h_i\le(z+1/2)^2\widehat k+1/4 .
$$
Kod w to $\sum_{\{i,j\}\subset C}p_{ij}\ge2e_C+6$
z twierdzenia 11 Wang i in., nE oznacza $e_C\ge0$.
Wiersze t, c, r, s, b, o3, p3, l3, a3, rv1, rv2, px1, pp i pp2
mają znaczenie i uzasadnienie z
[079, §§3–4](../079-piec-krotkie/README.md). Stosujemy tylko
$h_i\le H,\ell_i\le U$ oraz $s^2\le1/49$.
Przy pp i pp2 wszystkie dodatkowe granice przedziałów muszą
wynikać z dotychczasowych podziałów gałęzi.

## 3. Sprawdzanie reszt

Drzewo zaczynamy od $0\le x_i\le1$. Węzeł $[i,b,l,r]$ dzieli
przy $x_i=b/10^4$. Obie części zawierają punkt podziału.
Liść podaje listę wierszy w postaci [waga, kod, argumenty].
Od lewej strony (1) pomnożonej przez $10^{14}$ odejmujemy
te nierówności zapisane jako formy niedodatnie, z dodatnimi
wagami całkowitymi. Dla każdej dopuszczalnej tabeli reszta $R$
jest więc co najmniej tak duża, jak przeskalowany cel.
Sprawdzamy $R\le0$ na dwa sposoby.

W pierwszym wystarczają przedziały z (2) oraz $0\le p_{ij},z_i\le1$.
W drugim, jak w [079, §5](../079-piec-krotkie/README.md), używamy
$$
 F_*=\sum_{i\notin S}\ell_i+\sum_{i\in S}(M-h_i)
             +\sum_{i\in S}p_{iS_0},\qquad S_0\in S .
$$
Dodajemy $\varepsilon F_*$, $\varepsilon=10^{10}$, do reszty.
Niech $R'=R+\varepsilon F_*$. Ograniczymy zmianę każdej zmiennej
przy następującym podstawieniu przez $20F_*$.

* Ustalamy $d_0=N=0$ i $M'=1/(2L-1)$. Z $h_{S_0}\le M-2d_0$
  mamy $2d_0\le F_*$. Zatem $N\le7d_0$ i
  $M-M'=(6+M')d_0\le7d_0$ wystarczają.
* Każdy punkt poza $S$ przesuwamy do bliższego końca średnicy.
  Punkty z $S$ przesuwamy najpierw do $S_0$. Każda zmiana
  odpowiedniej odległości wynosi najwyżej $2F_*$ z trójkąta.
* Odległości $S_0$ do $P,Q$ zmieniamy na
  $((1+M'+v)/2,(1+M'-v)/2)$. Gdy $S$ ma jedną barwę, zachowujemy
  różnicę odległości po obcięciu do $|v|\le1-M'$ z właściwym znakiem.
  Zmiana różnicy jest najwyżej $|M'-h_{S_0}|$. Przy obu barwach
  bierzemy $v=0$. Wtedy stara różnica ma moduł najwyżej $2F_*$
  przez trójkąt z punktem przeciwnej barwy z $S$. W obu przypadkach
  $|M'-h_{S_0}|\le7d_0+F_*$, więc wszystkie zmiany odległości,
  także po pierwszym kroku, są mniejsze lub równe $20F_*$.
* Dla $z_i$ wstawiamy $0$ poza $S$, a na $S$ wartość
  $(L-A)M'$. Wystarczy $0\le L-A\le1$ oraz $h_i\le\ell_i$
  poza $S$ i $|M'-h_i|\le7d_0+F_*$ na $S$.

Sprawdzian potwierdza, że suma modułów współczynników zmiennych
w $R'$ pomnożona przez 20 jest mniejsza niż $\varepsilon$. Po
podstawieniu sprawdza niedodatniość przy $v=0$ i ewentualnym
drugim końcu przedziału. Dla każdego z tych wyborów wynik jest
afiniczny w $M'$, bo $(L-A)M'=1/2+(1/2-A)M'$. Wystarczą
$L=A,B$. Przed podstawieniem zatem $R'\le\varepsilon F_*$,
czyli $R\le0$. To wyklucza (1). Pierwszy test daje zawsze $R<0$,
a drugi daje $R<0$ dla $F_*>0$.

**Wniosek o równości.** W układach 027 z trzema dodatnimi
$e_C$ nie ma równości. Gdyby suma wynosiła $2M$, mielibyśmy
$F_*=0$. Każdy punkt poza $S$ leżałby w $P$ albo $Q$.
W każdym z 12 układów przynajmniej jeden z trzech pięciokątów
nie zawiera żadnej pozycji z $S$. Jego $e_C$ nie może być dodatnie.
Wniosek stosujemy również wtedy, gdy $e_C\ge0$ dla wszystkich cykli
i dopiero chcemy wykazać, że co najmniej jeden z nich spełnia $e_C=0$.

## 4. Odtworzenie

[Certyfikat](trojki.json.gz) obejmuje wszystkie 12 układów, 25 drzew
i 257 liści. W 208 liściach wystarczy pierwszy test, w 49 drugi.
Wagi wyszukano metodami programowania liniowego. Samo sprawdzenie
wykorzystuje wyłącznie liczby całkowite i ułamki. Z katalogu
głównego projektu wykonaj w Pythonie 3.10 lub nowszym

    python -B -X utf8 paper/v4.0/data/086-piec-duze-a/sprawdz.py

[Dowód dla pozostałych parametrów](../085-piec-male-a/README.md)
ma odrębny sprawdzian. Oba dowody korzystają z [084](../084-para-piec/README.md).
