# Dokładna wartość dla sklejki trzech pięciokątów

Niech $G$ będzie sumą trzech rozłącznych krawędziowo cykli

$$
(0,1,2,3,4),\qquad (0,3,5,1,6),\qquad (1,4,6,3,7).
$$

Ten rozkład jest niezgodny i $\kappa_{\rm P}(G)=121/10$. Górna granica
wynika z nierówności trójkąta i dwóch testów mas.

## Górna granica

Połóżmy $A=\{0,2,4,5,7\}$, $B=\{1,3\}$, $p=0$, $q=4$, $s=6$
oraz $Z=A\setminus\{p,q\}$. Graf ma wszystkie krawędzie między $A$ i $B$,
obie krawędzie między $B$ i $s$ oraz trzy krawędzie $pq,ps,qs$.

Niech $d$ będzie pseudometryką spełniającą test mas
$\sum_{i<j} w_i w_jd_{ij}\le (\sum_i w_i)^2/4$ dla wszystkich
nieujemnych mas $w_i$. Dla każdego $b\in B$ dajemy masę 5 punktowi $b$
oraz po 1 każdemu punktowi w $A\cup\{s\}$. Łączna masa wynosi 11.
Po podzieleniu obu testów przez 5 i zsumowaniu otrzymujemy

$$
U:=\frac25\sum_{a<a'\,\in A}d_{aa'}
+\sum_{a\in A,\ b\in B}d_{ab}
+\frac25\sum_{a\in A}d_{as}
+\sum_{b\in B}d_{bs}
\ \le\ \frac{121}{10}.
$$

Odejmijmy sumę $Y=\sum_{ij\in E(G)}d_{ij}$. Ponieważ $|Z|=3$,

$$
5(U-Y)=2\sum_{z\in Z}(d_{pz}+d_{qz})
+2\sum_{z<z'\,\in Z}d_{zz'}
-3d_{pq}+\sum_{z\in Z}(2d_{zs}-d_{ps}-d_{qs}).
$$

Dla każdego $z\in Z$ nierówności trójkąta dają
$2d_{zs}-d_{ps}-d_{qs}\ge-d_{pz}-d_{qz}$ oraz
$d_{pz}+d_{qz}\ge d_{pq}$. Stąd $U\ge Y$.

## Osiągalność

Zbiory $A$, $B$ i $\{s\}$ umieszczamy w trzech punktach. W
[metryce trzech punktów](../002-cykl/README.md) wybieramy parametr $1/10$.
Odległość między $A$ i $B$ wynosi $99/100$, a odległości od trzeciego
punktu wynoszą $11/20$. Między klasami mamy odpowiednio 10, 2 i 2
krawędzie, więc

$$
Y=10\cdot\frac{99}{100}+4\cdot\frac{11}{20}=\frac{121}{10}.
$$

Na wierzchołkach $\{0,1,4,6\}$ jest klika $K_4$. Zgodne kolorowanie
rozkładu barwami A, B i S byłoby poprawnym kolorowaniem całego grafu
trzema barwami. Klika je wyklucza.
