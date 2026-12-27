# 033 · Dlaczego sam wybór zachłanny nie wystarcza od czterech cykli

W [026](../026-lokalizacja/README.md) wybór S według malejącego $h$
rozstrzyga przypadek $t\ge27$. Przy $t=4$ istnieje **zgodny** rozkład
i dopuszczalna tabela o sumie ponad $T(4)$, dla których ten sam algorytm
przy pewnej kolejności remisów pozostawia krawędź bez S.
To wyklucza dowód, który miałby uzasadnić sukces każdego takiego wyboru.
Przykład nie obala wzoru dla rozkładów niezgodnych.

## 1. Cztery pozycje

W skali średnicy użyjmy pozycji $P,Q,F,G$ oraz odległości
$$
p_{PQ}=1,\quad p_{PF}=p_{PG}=a=\frac9{50},\quad
p_{QF}=p_{QG}=w=\frac{229}{250},\quad p_{FG}=b=2aw=\frac{2061}{6250}.
$$
Mamy $h=a+w-1=12/125$. Trójkąty wynikają z $a+w>1$,
$b\le2\min(a,w)$, $a,w\le1$. Trzy iloczyny przeciwległych boków
wynoszą $b,aw,aw$. Nierówność Ptolemeusza zachodzi.

Niech $D=1-h^2/b=1113/1145$ i $d=Dp$. Przy całkowitej masie 1
oznaczmy masy na $F,G$ przez $f,g$, ich sumę przez $c$,
a masy na $P,Q$ przez $(1-c)/2+v,(1-c)/2-v$. Wówczas
$$
\begin{aligned}
4\sum_{i<j}z_i z_j p_{ij}
&=(1-c)^2-4v^2+2c(1-c)(a+w)+4cv(a-w)+4bfg\\
&\le 1+2ch-(b-h^2)c^2\le 1+\frac{h^2}{b-h^2}=\frac1D .
\end{aligned}
$$
Pierwsza górna granica wynika z $4fg\le c^2$ i uzupełnienia kwadratu
w $v$. Użyliśmy $4aw=2b$. Obie granice są osiągane dla
$c=h/(b-h^2)=1000/3339$, $f=g=c/2$, $v=c(a-w)/2$.
Stąd $d$ ma pojemność 1.

## 2. Rozkład i porządek

Weźmy zwykłą ścieżkę $z_0,z_1,z_2,z_3,z_4$ na pięciu wierzchołkach.
Dla każdej z czterech krawędzi dodajmy między jej końcami osobną
ścieżkę o czterech krawędziach na trzech nowych wierzchołkach.
Otrzymujemy spójny graf prosty z rozkładem na cztery pięciokąty.
Wierzchołki $z_i$ o parzystych indeksach przenieśmy do $F$,
pozostałe do $G$. Trzy nowe wierzchołki każdej ścieżki przenieśmy
odpowiednio do $Q,P,Q$. Suma obwodów przekracza próg o
$$
4D(2+2w+b)-T(4)
=4D(2+2w+b)-\frac{841}{52}
=\frac{1622147}{186062500}>0.
$$
Jednobarwne są dokładnie cztery pierwotne krawędzie. Wszystkie $z_i$
są dozwolone i mają tę samą wysokość $h$. Przy kolejności
$z_0,z_3,z_1,z_2,z_4$ algorytm wybiera tylko $z_0,z_3$.
Krawędź $z_1z_2$ pozostaje bez S, bo oba końce mają wcześniej wybranych
sąsiadów. Wybór wszystkich $z_i$ o parzystym indeksie daje zgodność.

W dalszych próbach rozróżniamy zatem rzeczywiste nieparzyste ścieżki
między zablokowanymi końcami i nieparzyste obręcze. [Test](sprawdz.py)
sprawdza przykład i wszystkie $5!$ porządków.
