# Wspólny parametr i redukcja H47 dla pięciokątów

Dla ustalonej dopuszczalnej tabeli stosujemy [070](../070-piec-ulamki/README.md).
Piszemy $u=\max_C(Y_C-4)$,
$Z_B=\sum_{C\in B}(Y_C-4)$, $m=|B|$ i
$$
 F(x)=\frac{(x-1)^2}{4(3x+1)},\quad
 \sigma_x=\frac{x-1}{2(3x+1)},\quad
 v(a)=a-3a^2,\quad
 G_m(a)=(m-1)a-(3m+1)a^2 .
$$
Mamy $G_m(a)=m v(a)-a-a^2=F(m)-(3m+1)(a-\sigma_m)^2$
oraz $F'(x)=v(\sigma_x)$.
Wystarczy rozpatrywać $u<F'(6)=115/1444$ z [064](../064-piec-styczna/README.md).

## 1. Kryterium równoważne dla całej hipotezy

Dla każdej takiej tabeli musi istnieć **jeden parametr**
$a\in[1/10,1/7]$ spełniający
$$
 u\le v(a),\qquad Z_B\le G_{|B|}(a)
 \quad\text{dla każdej niezgodnej podrodziny } B.              \tag{1}
$$
To również wystarcza do H47. Dla $\nu=0$ sumujemy $Y_C\le49/12$.
Gdy $\nu>0$, po zsumowaniu z wagami
pakowania i doliczeniu niewykorzystanej pojemności po $v(a)$ mamy
$\sum_C(Y_C-4)\le\nu G_{t/\nu}(a)\le\nu F(t/\nu)$.

Do konieczności przyjmijmy H47 na wszystkich grafach.
Jeśli nie ma niezgodnych podrodzin, wystarczy $a=1/7$.
W przeciwnym razie niech $m_0$ będzie ich minimalnym rozmiarem.
Na $x\ge m_0$ zdefiniujmy
$$
 g(x)=\max\left\{\sum_B p_B Z_B+
        \left(x-\sum_B p_B |B|\right)u:
        p_B\ge0,\ \sum_B p_B=1,\ \sum_B p_B |B|\le x\right\}.
$$
Jest to funkcja wklęsła i odcinkami afiniczna. Dla $x$ powyżej
największego rozmiaru ma nachylenie $u$. Jak w 070, §1 bierzemy
rozłączne kopie podrodzin $B$ w proporcjach dążących do $p_B$,
a pozostałe cykle dopełniamy kopiami najlepszego. Wzmocnienie
hipotezy do pakowania maksymalnego nie wpływa na argument.
Po przejściu do granicy $g\le F$.

Ponieważ $u<1/12$, wypukła funkcja $F-g$ osiąga minimum w skończonym
punkcie $x_*$. Prosta nachylenia $F'(x_*)$ przez $(x_*,g(x_*))$
jest nad $g$. W punkcie wewnętrznym wynika to z porównania obu
pochodnych jednostronnych. W lewym końcu wystarcza porównanie
pochodnych prawostronnych. Tym bardziej nad $g$ leży styczna do $F$
w $x_*$. Stąd (1) dla $a=\sigma_{x_*}$, początkowo bez ograniczenia
do $[1/10,1/7]$.

Można zwiększyć $a<1/10$ do $1/10=\sigma_3$, gdyż $G_m$
dla $m\ge3$ rosną do tego punktu, a $Z_B\le0$ dla par z 045.
Można też zmniejszyć $a>1/7$ do $1/7=\sigma_9$.
Dla $m\le8$ działa monotoniczność, a dla $m\ge9$ z
[057, (1)](../057-piec-listy/README.md) mamy
$$
 Z_B\le F(9)+(m-9)u\le G_m(1/7).
$$
Przy obu zmianach $u\le v(a)$ zostaje zachowane.

**Postać przedziałowa.** Niech
$r_B=\sqrt{(F(m)-Z_B)/(3m+1)}$.
Pierwiastek jest rzeczywisty z [045](../045-wzor/README.md).
Warunek (1) jest równoważny
$$
 \max\left(\frac1{10},\frac16-\sqrt{\frac{1/12-u}{3}},
           \max_{|B|\ge4}(\sigma_{|B|}-r_B)\right)
 \le
 \min\left(\frac17,\min_{3\le |B|\le8}(\sigma_{|B|}+r_B)\right).
$$
Puste grupy pomijamy. Użyliśmy $G_2\ge0$ na badanym odcinku
i poprzedniej granicy z 057. Zatem prawy koniec mogą obniżyć tylko
podrodziny o rozmiarach 3–8.

## 2. Kryterium wystarczające o ograniczonym rozmiarze

Niech $D=1-s^2$ będzie średnicą. Spróbujmy
$$
 a=\min(1/7,\max(s,1/10)).
$$
Warunek $u\le v(a)$ jest automatyczny z 019 przy $s\le1/7$
i z 064 po wykluczeniu dużego $u$ przy $s\ge1/7$.
Pary spełniają (1).

**Przy $s\le1/7$** połóżmy $L=1/(2a)$,
$M=((L+1)s^2+1/(4L))/D$, $e_C=Y_C/D-4$.
Wystarczy dowieść
$$
 \sum_{C\in B} e_C\le(m-1)M .                                  \tag{2}
$$
Dla $s\ge1/10$ to dokładnie (1). Dla $s\le1/10$ różnica po
przeliczeniu na $Z_B$ wynosi $(2m-6)(s^2-1/100)\le0$
dla $m\ge3$. Gdyby (2) zawiodła, z [004](../004-rownosc/README.md)
mamy $0<e_C\le M$ na każdym cyklu. Z 019, (1) i §§3–4 wynika
jedna krawędź jednobarwna na cykl, gdyż
$94s^2/9-23/72<0$ oraz $e_C\le M_2<1/2$.
Jak w 045 musi istnieć nieparzysta obręcz albo nieparzysta prosta
ścieżka między dwoma zablokowanymi końcami. Każdy podzbiór $r$ cykli
nadal spełnia $\sum e_C>(r-1)M$, bo reszta ma $e_C\le M$.

[Obręcze](obrecze.md) wykluczają pierwszy przypadek w każdej długości.
[Blokady środkowe, także zewnętrzne w §6](wewnetrzne.md)
i [blokady boczne](zewnetrzne.md) wykluczają w drugim przypadku
wszystkie długości co najmniej pięć. Na wspólnym świadku dwa końce
tej samej barwy muszą leżeć na $j,j'$.
Zostają wyłącznie ścieżki długości **1 lub 3**, czyli najwyżej pięć
cykli razem ze świadkami. Przy $m\ge3$ można uzupełnić dwa cykle
dowolnym trzecim. Wystarczyłoby wykazać (2) dla układów z 027
bez trójkąta oraz z 034 w wierszach joint, middle, far, outer.
Nie zakładamy niezgodności tak wybranych cykli. Wystarczają wskazane
położenia i porządek. Z 027 i 034 bierzemy wyłącznie listy konfiguracji.
Certyfikaty w tych katalogach mają inne zakresy i nie dowodzą (2)
dla zmiennego $L$.

**Przy $s\ge1/7$** dla $m\ge9$ wystarcza 057 jak wyżej.
Pozostaje sześć stałych celów
$$
 Z_B\le(4m-8)/49,\qquad 3\le m\le8.                            \tag{3}
$$
Naruszenie dla $m$ zachowuje się po przejściu do dowolnego podzbioru
$r$ cykli z prawą stroną $(4r-8)/49$, bo $u\le4/49$.
Również tu wystarczy rozpatrywać cykle o jednej krawędzi jednobarwnej.
Istotnie, z (3) przy założeniu naruszenia i z 019 dla $q=s^2$
mamy $q<1/8-4/147<1/10$ oraz
$$
 e_CD>4(q-1/49)+(m-1)[4/49-1/8+q]_+ .
$$
Po wstawieniu tego ograniczenia do
$94q/9-23/72-17e_CD/9$ otrzymujemy funkcję odcinkami afiniczną
rosnącą do $q=1/8-4/49$, potem malejącą, z maksimum $-47/1176$.
Ponadto $e_C\le(1/8+3q)/(1-q)<1/2$.
Stosujemy 019, §4. Dla $s\le1/6$ także w tym zakresie odpadają
wszystkie obręcze i długie ścieżki z samymi blokadami środkowymi.
Rzeczywiście przy $L=7/2$ mamy dla $r\le8$
$$
 D(r-1)M_L-4rq=(r-1)/14+(r-9)q/2\le(4r-8)/49 .
$$

Otrzymujemy zatem redukcję do skończonej listy rozmiarów.
Sam wybór $a$ w §2 jest warunkiem wystarczającym. Ewentualne
obalenie jednego z tych celów nie obala H47 bez sprawdzenia §1.
