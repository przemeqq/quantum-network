# 037 · Strata na cyklu blokującym jeden koniec

Niech $6\le t\le26$. Przyjmijmy przekroczenie progu $T(t)$ i oznaczenia
z [031, §1](../031-blokady/README.md). Dla punktu $i$ piszemy
$$
Z(i)=\frac{t_i}{2}+\beta h_i,\qquad
\beta=\begin{cases}
7/20 & t=6,7,\\
1/4 & 8\le t\le26.
\end{cases}
$$
**Lemat.** Niech $C=(c,j,y,j',d)$ będzie jednym z pięciokątów,
gdzie $cd$ to jego krawędź jednobarwna. Dla dowolnego
$i\in\{j,y,j'\}$ zachodzi
$$
\boxed{e_C+Z(i)\le M.}
$$
Lemat pozwala w sumie obwodów zastąpić cykl z jedną blokadą przez
$M-Z(i)$. Nie sumujemy opłat za dwa punkty tego samego cyklu.

## 1. Trzy przypadki

Numerujemy pozycje $c,d,j,y,j'$ od 0 do 4. Barwy to odpowiednio
$P,P,Q,P,Q$ po nazwaniu stron. Przy $i=y$ możemy odwrócić cykl,
by $x_c\ge x_d$ dla $x_v=\ell_v+t_v$. Daje to przypadek `y_0`.
Przy $i=j,j'$ odwracamy w razie potrzeby cykl, by $i=j$.
Sprawdzamy oba porządki $x_c\ge x_d$ i $x_d\ge x_c$
(`j_0` i `j_1`). Nierówności słabe pokrywają remisy.

## 2. Dodatkowe wiersze

Stosujemy [weryfikator z 031](../031-blokady/sprawdz.py) do celu
$e_C+Z(i)-M$ z jednym wyróżnionym końcem $S$ o większym $x$.
Poniższe uzupełnienia weryfikatora są przydatne też dla kilku cykli.
Wszystkie liczby dziesiętne są dokładne.

* `tm` oznacza $t\delta\le M$. Wiersz `cmin` oznacza
  $(t-1)\delta\le e_C$. Pierwsze wynika z $\sum_C(M-e_C)<M$
  i $M-e_C\ge\delta$. Drugie dostajemy, szacując każdy z $t-1$
  pozostałych składników przez $M-\delta$.
* Dla $t\ge5$ możemy przyjąć $H=0.379$ przy $t\le8$ oraz
  $H=0.338$ przy $t\ge9$. Istotnie, przy $s=\sqrt{1-D}$ mamy
  z [019, §§1–2](../019-piec/README.md)
  $1/8-s^2>1/[L(L+1)]$. Dla $L\le4$ dostajemy $s^2<3/40$,
  dla $L\le7/2$ mamy $s^2<1/16$. W obu zakresach
  $h_i\le s/(1-s)<H$ z [005, (6)](../005-nieparzyste/README.md).
  To wiersz `H3`. Kody `o3,p3,a3,l3` powtarzają wzory
  `o,p,a,l` z [027, §2](../027-trzy-pieciokaty/README.md)
  z tym $H$ zamiast $0.436$ i $(1+H)/2$ zamiast $0.718$.
* Przy $A\le x_i\le B$ w bieżącym węźle przyjmujemy
  $U_i=\min(B,(B+H)/2)$ oraz $V_i=\min(1,1-(A-H)/2)$.
  Stąd $\ell_i\le U_i$, $w_i\le V_i$. Wiersz `rv1` oznacza
  odwrotną nierówność Ptolemeusza z 031 w postaci
  $p_{iP_j}-p_{ij}\le U_i t_j+V_i\ell_j$ przy tych samych barwach,
  gdzie $P_j$ to bliższy koniec średnicy dla $j$. Przy różnych barwach
  zamieniamy $U_i,V_i$ miejscami.
* Przy różnych barwach dodatkowy wiersz `rv2` ma postać
  $w_i-p_{ij}\le(1+\min(B,H))t_j+U_i h_j$.
  Istotnie $p_{ij}\ge w_i w_j-\ell_i\ell_j$, zatem
  $w_i-p_{ij}\le(1+h_i)t_j+\ell_i h_j$ i $h_i\le x_i$.

## 3. Sprawdzenie

[Skrypt](sprawdz.py) niezależnie od [danych](certyfikat.json.gz)
odtwarza wszystkie 63 przypadki, cel oraz wiersze ograniczeń.
Zasady odczytu mnożników i zaokrąglania reszty opisuje
[031, §3](../031-blokady/README.md). W 191 liściach od razu wystarczają
przedziały, w jednym stosujemy przedziały po dodaniu $F/5000$,
a w 63 projekcję na trzy punkty. Każdy liść potwierdza
niedodatniość celu. Do sprawdzenia wystarcza standardowy Python od 3.10.

    python -B -X utf8 paper/v4.0/data/037-oplaty/sprawdz.py
