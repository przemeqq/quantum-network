# Dwa pięciokąty i przypadek brzegowy przy trzech

Niech $G$ będzie sumą dwóch krawędziowo rozłącznych cykli $C_5$.
Niech $r$ oznacza liczbę ich wspólnych wierzchołków.
Górną granicą addytywną jest $2\cdot49/12=49/6$.

| $r$ | Liczba sklejeń etykietowanych | $\kappa_{\rm P}$ | Strata |
|---|---:|---:|---:|
| 0–3 | 376 | $49/6$ | 0 |
| 4 | 50 | 8 | $1/6$ |
| 5 | 10 | $25/4$ | $23/12$ |

### Co najwyżej trzy wspólne wierzchołki

Dla $r=0$ stosujemy dwa razy te same trzy punkty optymalnego pięciokąta.
Dla $1\le r\le2$ wybieramy jeden wspólny wierzchołek jako S. Na każdej
pozostałej ścieżce można zamienić A z B, aby uzgodnić ewentualny drugi
wspólny wierzchołek.

Przy $r=3$ każda para wspólnych wierzchołków wyznacza w każdym cyklu jeden
odcinek omijający trzeci. Trzy długości takich odcinków sumują się do 5.
Dlatego w obu cyklach parzystości różnią się na zerze albo na dwóch odcinkach.
Wybieramy odcinek o zgodnej parzystości, a pominięty wierzchołek oznaczamy S.
Pozostaje ustalić jednakowy pierwszy kolor odcinka. Ten argument działa
dla dowolnej pary cykli nieparzystych.

### Cztery wspólne wierzchołki

Na części wspólnej każdy cykl wyznacza ścieżkę o trzech krawędziach.
Obie ścieżki tworzą $K_4$. Każdy z czterech wspólnych wierzchołków jest końcem
dokładnie jednej ścieżki. Test masy jednostkowej na klice daje co najwyżej 4.
Cztery pozostałe krawędzie dają najwyżej 4 łącznie. Aby osiągnąć 8, obu końcom
pierwszej ścieżki dajemy A, obu końcom drugiej B. W każdym cyklu wierzchołek
prywatny dostaje kolor przeciwny do swoich sąsiadów. W klice przecinamy cztery
krawędzie, na zewnątrz wszystkie.

### Pięć wspólnych wierzchołków

Suma cykli jest grafem $K_5$. Jednostkowe masy dają górne ograniczenie $25/4$.
Równość daje podział o rozmiarach klas $2,2,1$ i wagach między klasami
$(4,2,2)$ w [metryce trzech punktów](../002-cykl/README.md) z $s=1/4$.
Inne optimum ma wszystkie odległości między różnymi punktami równe $5/8$.
Nierówność masy wynika wtedy z $(\sum_i w_i)^2\le5\sum_i w_i^2$.

Najmniejsza dodatnia strata dla dwóch pięciokątów to zatem $1/6$.
Podstawienie $n=5,t=2$ do (4) dałoby $1/6-1/28$, więc byłoby błędne.

### Trzy lub więcej pięciokątów

Konstrukcję o wartości $T$ z [§3](README.md) daje już osiem wierzchołków.

$$
(0,1,2,3,4),\qquad (0,3,5,1,6),\qquad (1,4,6,3,7).
$$

Na $\{0,1,4,6\}$ jest $K_4$, co wyklucza zgodne kolorowanie.
Dla $\mathrm A=\{0,2,4,5,7\}$, $\mathrm B=\{1,3\}$, $\mathrm S=\{6\}$
jedyną jednobarwną krawędzią jest $04$. Wagi pomiędzy klasami wynoszą
$(10,2,2)$. Dołączając kolejne pięciokąty tylko w 0 i wprowadzając po
jednym prywatnym S, otrzymujemy $(3t+1,t-1,t-1)$. Jest to dowód osiągalności
wartości $4t+(t-1)^2/[4(3t+1)]$ przez dopuszczalną tabelę odległości.
Sam przykład nie dowodzi górnej granicy dla całej klasy.

[Program](check_odd.py) przegląda wszystkie 1546 częściowych bijekcji
wierzchołków dwóch pięciokątów. Pozostaje 436 bez wspólnych krawędzi.
Program sprawdza także konstrukcje dla $3\le t\le16$.
