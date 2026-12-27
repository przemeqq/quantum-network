# Dokładna wartość dla nieskończonej rodziny sieci pięciokątów

Niech $3\le m\le t$, gdzie $m=2k+1$ jest nieparzyste. Użyjmy wierzchołków
$b_0,b_1$ oraz $v_i,z_i$ dla $0\le i<m$, z indeksami modulo $m$.
Rdzeń tworzą pięciokąty

$$
C_i=(v_i,v_{i+1},b_0,z_i,b_1).
$$

Jest to graf $K_{2,2m}$ z dodanym cyklem $C_m$ na pozycjach $v_i$.
Każda krawędź występuje dokładnie raz. Sam rdzeń nie jest trójkolorowalny,
bo nieparzysty cykl wymaga trzech barw, a $b_0$ sąsiaduje z każdym jego
wierzchołkiem. Każdy rozkład zawierający rdzeń jest więc niezgodny.

**Twierdzenie.** Do rdzenia można dołączyć dowolne $t-m$ pięciokątów
bez powtarzania krawędzi. Wówczas

$$
\kappa_{\rm P}(G)\le T(t)=4t+\frac{(t-1)^2}{4(3t+1)}.
$$

Równość zachodzi między innymi wtedy, gdy każdy dodatkowy pięciokąt
ma tylko jeden punkt wspólny z wcześniejszym grafem. Można je też
dołączyć jako rozłączne składowe. Dla $t=m$ górna granica wymaga
tylko nierówności trójkąta i testu mas. Przypadek $t=m=3$ daje
[przykład ośmiowierzchołkowy](przyklad.md) po zmianie nazw.

## 1. Dwa testy mas

Niech $D$ będzie średnicą pełnej tabeli. Oznaczmy przez $R$ obwód cyklu
na $v_i$, przez $Y$ sumę długości krawędzi rdzenia i połóżmy

$$
L=\frac{3t+1}{t-1},\qquad a=kL,\qquad
c=1-\frac{(3m+1)/2-a}{m}.
$$

Mamy $3k\le a\le3k+2=(3m+1)/2$, więc $1-2/m\le c\le1$.
Każdemu $v_i$ dajemy masę 1, każdemu $z_i$ masę $c$.
Niech $S$ będzie sumą odległości po nieuporządkowanych parach tych
$2m$ punktów z wagami równymi iloczynom mas.

Każdy wiersz odległości od punktu $z_i$ do wszystkich $v_j$ ma sumę
co najmniej $R/2$ z trójkąta dla każdej krawędzi cyklu.
Same pary $v_i,v_j$ wnoszą co najmniej $(m+1)R/4$. Istotnie, w wierszu
od $v_i$ liczymy obie krawędzie przy $v_i$, a pozostałe $m-3$ punkty
parujemy kolejno wzdłuż cyklu. Odległość każdej pary jest najwyżej
sumą odległości do $v_i$. W sumie po wierszach każda krawędź występuje
$(m+1)/2$ razy. Stąd

$$
S\ge\left(\frac{m+1}4+\frac{mc}2\right)R=\frac a2 R.
$$

W dwóch osobnych testach dajemy dodatkowo masę $a$ kolejno na $b_0$
i na $b_1$. Każdy wektor ma sumę $a+m+mc=2a+k$.
Po dodaniu wyników i podzieleniu przez $a$ część wewnętrzna $2S/a$
pokrywa $R$. Wszystkie krawędzie $v_i b_j$ mają współczynnik 1,
a wszystkie $z_i b_j$ współczynnik $c$. Pozostałą część tych długości
ograniczamy średnicą. Zatem

$$
\begin{aligned}
Y&\le\frac{(2a+k)^2}{2a}+2m(1-c)D\\
 &=4mD+(m-1)\left((L+1)(1-D)+\frac1{4L}\right).
\end{aligned} \tag{1}
$$

## 2. Pozostałe cykle

Każdy z pozostałych $t-m$ obwodów jest najwyżej

$$
4D+(L+1)(1-D)+\frac1{4L}
$$

z [004, (1)](../004-rownosc/README.md) z parametrem $L\ge3$.
Po dodaniu do (1) współczynnik przy $D$ znika, bo
$(t-1)(L+1)=4t$. Dostajemy $4t+(t-1)/(4L)=T(t)$.
Przy $m=t$ mamy $c=1$, więc już (1) daje twierdzenie.

## 3. Osiągalność

Nadajemy $b_0,b_1$ barwę B, a wszystkim $z_i$ barwę A.
Na cyklu $v_i$ używamy naprzemiennie A, S, zaczynając i kończąc na A.
Jedyna krawędź jednobarwna ma oba końce A. Między klasami AB, AS, BS
jest odpowiednio $3m+1,m-1,m-1$ krawędzi.
Na każdym nowym pięciokącie z co najwyżej jednym ustalonym wierzchołkiem
można wybrać jeden S oraz naprzemienną ścieżkę A, B po jego usunięciu.
Zwiększa to liczby o $3,1,1$. Końcowy profil wynosi $(3t+1,t-1,t-1)$.
[Trzy punkty](../002-cykl/README.md) o parametrze $1/(2L)$ dają dokładnie
$T(t)$. To dowodzi ostrości dla wszystkich $t\ge3$, także w klasie spójnej
z opisanym rdzeniem.
