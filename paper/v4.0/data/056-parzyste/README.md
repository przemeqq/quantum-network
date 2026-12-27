# 056 · Ostra granica dla wielu przeszkód w rozkładach na cykle parzyste

## 1. Twierdzenie

Niech graf prosty $G$ ma ustalony rozkład $\mathcal C$ na $t\ge1$
rozłącznych krawędziowo cykli tej samej parzystej długości $n\ge4$.
Połóżmy $W=nt$. Niech $\nu$ będzie łączną wagą **dowolnego** ułamkowego
pakowania niedwudzielnych podrodzin, przy pojemności jeden na każdy
cykl rozkładu, jak w [046](../046-pakowanie/README.md). Wtedy

$$
\boxed{\displaystyle \kappa_{\rm P}(G)\le W-2\nu+\frac{\nu^2}{W-4\nu}.} \tag{1}
$$

Można wziąć optymalną wagę $\nu(\mathcal C)$. Najlepszy wynik po różnych
rozkładach daje największa waga. Dla każdej całkowitej pary $t,\nu$
z $0\le2\nu\le t$ istnieje spójny przykład osiągający (1).
Dla kwadratów otrzymujemy
$$
4t-\kappa_{\rm P}(G)\ge2\nu-\frac{\nu^2}{4(t-\nu)}.
$$
Przy $\nu=1$ odzyskujemy [003](../003-parzyste/README.md), a przy
$\nu=t/2$ i $n=4$ współczynnik $7/4$ przed $\nu$ z 046.
Pomiędzy tymi wartościami nowa granica jest silniejsza od $7\nu/4$.

**Równość.** Przy $\nu=0$ równość oznacza dwudzielność. Przy $\nu>0$
równość zachodzi wtedy i tylko wtedy, gdy istnieje trójpodział A, B, S
o liczbach krawędzi między klasami
$$
(W_{AB},W_{AS},W_{BS})=(W-4\nu,2\nu,2\nu).
$$
Wtedy $\nu$ jest całkowite, $\operatorname{MaxCut}(G)=W-2\nu$,
a **każda** optymalna pseudometryka na wierzchołkach należących do cykli
po utożsamieniu odległości zerowych ma trzy punkty.
Odpowiadające im odległości to $1-u^2,(1+u)/2,(1+u)/2$ dla
$u=\nu/(W-4\nu)$.

## 2. Dowód granicy

Każda podrodzina w pakowaniu liczy co najmniej dwa cykle,
więc $2\nu\le t$. Dla $\nu=0$ stosujemy $d\le1$ i 003.
Przy $\nu>0$ połóżmy $b=2\nu$, $z=W/b-2\ge n-2\ge2$.
Wybieramy w każdym bloku dwa rozłączne krawędziowo cykle nieparzyste
jak w [053](../053-mala-srednica/parzyste-duze-s/README.md). Każdy
dostaje wagę swojego bloku. Gdy $n=4$, używamy wyboru z §3 notatki 053.
Łączna waga wynosi $b$, a obciążenie każdej krawędzi jest najwyżej 1.

Niech $D=\max d=1-s^2>0$, $s\ge0$. Przy $D=0$ teza jest oczywista.
Dla cyklu nieparzystego $C$ długości $2k+1$ oznaczamy jego obwód
przez $Y_C$ i piszemy
$$
e_C=Y_C/D-2k,\qquad M_z=\frac{(z+1)s^2+1/(4z)}D.
$$
Wartość oczekiwaną liczymy z wagami wybranych cykli podzielonymi przez $b$.
W szczególności $\mathbb E k\le(z+1)/2<z$. Resztę krawędzi liczymy
po $D$ za jednostkę wagi. Stąd
$$
\sum_{ij\in E(G)}d(i,j)\le bD(z+1+\mathbb E e_C).
$$
Wystarczy $\mathbb E e_C\le M_z$, bo $bD(z+1+M_z)=W-b+b/(4z)$.

Dla $0\le s\le1/4$ z [051](../051-srednica/README.md) mamy
$$
e_C\le H=\frac{s}{1-s}\le M_z,\qquad M_z-H=\frac{(2zs-1)^2}{4zD}.
$$
Przy $s\ge1/4$ i $n\ge6$ wystarcza §2 notatki 053.
Dla $n=4$ używamy następującego pokrycia.

| Przedział $z$ | Zakres od $s=0$ w [054](../054-dalsza-srednica/README.md) | Dalszy zakres w [055](../055-kwadraty/README.md) |
|---|---:|---:|
| $[2,2{,}05]$ | do $0{,}277$ | od $0{,}277$ do $0{,}287$ |
| $[2{,}05,2{,}10]$ | do $0{,}2831$ | od $0{,}2831$ do $0{,}287$ |
| $[2{,}10,\infty)$ | do $0{,}287$ | zbędny |

Przy $s\ge0{,}287$ wystarcza §3 notatki 053, bo $s_*<0{,}287$.
W 054 każdy cykl spełnia granicę osobno. W 053 i 055 korzystamy
z granicy dla średniej. To kończy dowód (1).

## 3. Warunki równości

Jeśli $z=2$, to $n=4$ i $2\nu=t$. Każdy blok dodatniej wagi ma wtedy
rozmiar dwa. Wybrane cykle nieparzyste mają długości najwyżej 3 i 5.
Stosujemy [004](../004-rownosc/README.md) z $W/b=4$.

Niech $z>2$. Pokażemy, że równość wymaga $s=1/(2z)<1/4$.
Dla $s\le1/4$ wynika to z powyższej różnicy $M_z-H$.
Przy $s\ge1/2$ mamy $M_z>1$. Dla $1/4\le s<1/2$ wprowadzamy
$a=1/(2s)$ i $f_a(v)=(v-a)_+^2/v$ jak w 053.

* Przy $n\ge6$ w (2) notatki 053 pozostaje dodatni zapas
  $f_a(n-2)/2$, bo $n-2\ge4$ i $f_a'(v)\ge3/4$ na $v\ge n-2$.
* W zakresach 054 istnieje cykl o dodatniej wadze z $k<z$.
  Stosujemy na nim [004, (1)](../004-rownosc/README.md)
  z $y=\max(k,2)<z$. Wtedy $e_C\le M_y<M_z$.
* W zakresach 055 porównanie w §2 jest ścisłe. Dla $s\ge0{,}287$
  mamy $a<a_*$ z 053, §3. Dla $a\le8/5$ zachodzi
  $(\sqrt2-1)a-a^2/4>0$. Na kolejnych przedziałach mamy
  $G(a,r)>0$ odpowiednio dla $r=391/1000$ lub $r=R(a)$ z 053.

Wobec tego przy równości $s=1/(2z)$, każdy wybrany cykl dodatniej
wagi spełnia $e_C=H$ i każda niewykorzystana w pełni krawędź ma długość $D$.
Wybierzmy cykl z $k<z$. Argument [004, §§2–3](../004-rownosc/README.md)
dla **tego jednego cyklu** jest ważny, bo nasyca on test z parametrem $z$
przy każdej parze średnicowej. Daje trzy punkty $P,Q,S$ i jednoznaczność
pary średnicowej $P,Q$ w całej tabeli, z dokładnością do odległości zero.
Dla pozostałych cykli z $k\le z$ działa §4 tej samej notatki.

### Długi cykl

Dla $k>z$ nie wolno wprost zastosować tamtego testu mas. Przechodzimy
do dowodu 051. Także przy $e_C=H$ na cyklu występuje dokładnie jedna
krawędź jednobarwna $a'b'$, bo zakaz trzech w §1 jest ścisły.
W §§2–5 za używane uznajemy strony z $\xi>\beta$ oraz te z
$\xi=\beta>0$. Wystarczy do tego słaba nierówność $\xi\ge\beta$
przy $\xi>0$. W 051, (3)–(9) i w teście wielościanu nie jest potrzebna
ścisłość $\xi>\beta$. W szczególności w dowodzie $3t\le h+4\beta$
warunek $h>2/15$ pochodzi z $\ell_J>1/3$.

Po wstawieniu dolnej granicy (6) w (7) notatki 051 współczynnik
przy $z$ po prawej stronie jest równy
$$
-R+\sum_i(\xi_i-\beta_i-r_i h_i').
$$
Tutaj $h_i'$ dotyczy sąsiada $J$ i $r_i=\tau x_i$ jak w 051.
Nieużywane strony wnoszą zero. Każda używana strona wnosi wartość
ściśle ujemną, bo $0<\xi_i\le x_i h_i'$ i $\tau>1$.
Przy ustalonych danych oceniamy tę afiniczną górną granicę
w $z=2$, bez zmiany metryki. Wynik jest niedodatni na mocy 051, §5. Ponieważ
nasze $z>2$, musi więc zachodzić $R=0$ i nie ma używanych stron.

Z (4) notatki 051 i testu mas z §2 wynika teraz
$H=e_C\le h_{a'}+h_{b'}\le H$. W nierówności
$R\ge\ell_{a'}t_{b'}+\ell_{b'}t_{a'}$ oba składniki znikają.
Jeśli oba $\ell$ są dodatnie, mamy $t_{a'}=t_{b'}=0$ i oba punkty
leżą w odległości $D$ od tego samego dalszego końca średnicy.
Jednoznaczność pary średnicowej wymusza oba $\ell=0$, sprzeczność.
Możemy więc przyjąć $b'=P$ w ilorazie, a $h_{a'}=H$.

Test z §2 notatki 051 jest nasycony i ma teraz masy $z,z,1$
w $P,Q,a'$. Z równości w wierszach otrzymujemy dwie równe odległości
$(1+s)/2$ od $a'$ do $P,Q$. Jak w 004, §4 porównanie z nasyconym
testem na $P,Q,S$ daje $d(a',S)=0$. W oszacowaniu obwodu (4)
notatki 051 nie może być żadnej straty. Każda nieużywana strona musi
mieć $\xi=\beta$, zatem $\xi=\beta=0$ według przyjętej reguły.
Wszystkie dalsze krawędzie na ścieżce mają długość $D$.
Poza dwiema krawędziami przy $a'$ cały cykl przebiega więc
naprzemiennie między $P$ i $Q$.

### Wspólny profil

Każdy wybrany cykl wnosi po jednej krawędzi AS i BS. Pozostałe
krawędzie oraz niewykorzystana waga łączą A z B. To daje podany profil.
W drugą stronę tabela trzech punktów z §1 jest dopuszczalna
przez [002](../002-cykl/README.md) i osiąga (1).
W każdym cięciu wybrane cykle nieparzyste wymuszają stratę co najmniej $b$
przez ograniczenia na krawędziach. Cięcie B przeciwko A i S osiąga $W-b$.
Każde cięcie grafu o parzystych stopniach ma parzystą wielkość.
Skoro $W$ też jest parzyste, $b=2\nu$ jest liczbą parzystą.

## 4. Ostrość i porównanie

Weźmy $\nu$ par z [003](../003-parzyste/README.md), każda z drogami
długości $1,n-1,2,n-2$ między jej dwoma końcami. Utożsamiamy w każdej
parze wyłącznie pierwszy koniec A z jednym wspólnym punktem,
a pozostałe $t-2\nu$ cykli przyłączamy wyłącznie w tym samym punkcie.
Każda para jest niezgodna. Usunięcie jednego cyklu z każdej pary
przywraca dwudzielność, więc optymalna waga pakowania wynosi dokładnie
$\nu$. Wspólny trójpodział z 003 daje wymagany profil.

Przy $\nu>0$ dolna granica straty w (1) wynosi $\nu g_n(t/\nu)$,
gdzie $g_n(m)=2-1/(nm-4)$. Z nierówności Jensena jak w
[047](../047-wiele-nieparzyste/README.md) wynika, że jest co najmniej
tak silna jak pełna suma z rozmiarami podrodzin w 046. Prawa strona
(1) ściśle maleje w $\nu$ na $[0,t/2]$, bo przy $v=\nu/(W-4\nu)\le1/4$
jej pochodna to $-2+2v+4v^2<0$.

[Sprawdzian](sprawdz.py) kontroluje profile konstrukcji i podział zakresów.
