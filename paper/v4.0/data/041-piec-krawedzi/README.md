# 041 · Pięć krawędzi jednobarwnych na ścieżce

**Twierdzenie.** Maksimum $\kappa_{\rm P}$ dla grafu prostego z niezgodnym
rozkładem na pięć rozłącznych krawędziowo pięciokątów wynosi
$$
T(5)=20+\frac14=\frac{81}{4}.
$$
W klasie grafów spójnych wynik jest ten sam. Równość osiąga
[rdzeń z 019](../019-piec/rodzina.md) dla $m=t=5$.

Załóżmy przekroczenie progu. Po nadaniu barw według bliższego końca
średnicy każdy pięciokąt ma dokładnie jedną krawędź jednobarwną
z [019](../019-piec/README.md). Niezgodność wymaga nieparzystego
cyklu takich krawędzi lub nieparzystej prostej ścieżki między
zablokowanymi punktami z [014](../014-obrecz/README.md). Cykl wyklucza
[035](../035-obrecz-pelna/README.md), a ścieżki długości 1 i 3
odpowiednio [031](../031-blokady/README.md) i [034](../034-sciezka-trzy/README.md).
Zostaje ścieżka długości 5.

## 1. Położenie blokad

Numerujemy punkty ścieżki od 0 do 5. Wszystkie mają tę samą barwę.
Każda krawędź ścieżki pochodzi z innego pięciokąta. Zapisujemy je jako
$$
C_k=(k,J_k,y_k,J'_k,k+1),\qquad 0\le k\le4 .
$$
Spośród trzech punktów wewnętrznych tylko $y_k$ ma barwę ścieżki.
Wybieramy $i,j$ takie, że $y_i=0$ i $y_j=5$. Mamy $1\le i\le4$,
$0\le j\le3$ i $i\ne j$. Pozostałe wspólne punkty rozdzielamy,
dopuszczając zerową odległość jak w [027, §1](../027-trzy-pieciokaty/README.md).

Porównujemy $x_v=\ell_v+t_v$ na krawędziach $12$ i $34$.
Cyfry $a,b\in\{0,1\}$ wybieramy tak, by
$x_{1+a}\ge x_{2-a}$ oraz $x_{3+b}\ge x_{4-b}$.
Mamy $13\cdot4=52$ czwórki $(i,j,a,b)$. Odwrócenie ścieżki daje
$(4-j,4-i,1-b,1-a)$. Sześć czwórek jest stałych, bo $i+j=4$,
$i\ne j$ i $a+b=1$. Z każdej pary pozostałych czwórek wystarcza
jedna, co daje $6+46/2=29$ przypadków.

## 2. Kontrola certyfikatów

W oznaczeniach [031, §1](../031-blokady/README.md) mamy $L=4$,
$M=(81k+1)/16$, gdzie $k=1/D-1$. Przekroczenie progu wymaga
$$
\sum_{r=0}^{4}e_{C_r}-4M>0.
$$
[Sprawdzian](sprawdz.py) buduje niezależnie od danych opis cykli,
barwy i porządki. Następnie przekazuje [29 drzew](piec.json.gz)
do [weryfikatora z 031](../031-blokady/sprawdz.py).
Stosujemy te same nierówności i sposób szukania mnożników co w 031.
Jak w [034, §3](../034-sciezka-trzy/README.md) przenosimy też granice
$x_v$ zgodnie z przyjętym porządkiem. Punktami wyróżnionymi przy
sprawdzaniu reszty są $S=1+a$ i $S'=3+b$.

W 305 liściach wystarczają od razu ograniczenia przez średnicę
i przedziały. W kolejnych 11 stosujemy je po dodaniu $F/5000$
z [031, §3](../031-blokady/README.md) w tej samej skali co cel.
W 21 liściach stosujemy odwzorowanie na trzy punkty.
We wszystkich przypadkach lewa strona jest niedodatnia, co daje
sprzeczność i kończy dowód.

## 3. Ścieżka długości pięć z blokadą zewnętrzną

**Lemat.** Niech $6\le t\le9$. Przy przekroczeniu progu $T(t)$
w oznaczeniach [031](../031-blokady/README.md) nie istnieje prosta
ścieżka pięciu krawędzi jednobarwnych między zablokowanymi końcami,
jeśli co najmniej jeden z tych końców jest zablokowany na cyklu
spoza pięciu cykli ścieżki.

Wybieramy po jednej blokadzie dla obu końców tak, by przynajmniej
jedna była zewnętrzna. Zachowujemy numerację ścieżki i porządki
$a,b$ z §1. Również w cyklu zewnętrznym rozdzielamy pozostałe
współwystąpienia według zasady z §1. Rozróżniamy trzy przypadki.

| Kod | Wybór blokad | Liczba drzew dla ustalonego $t$ |
|---|---|---:|
| `iEab` | Punkt 0 na $y_i$, punkt 5 na cyklu zewnętrznym | 16 |
| `JJab` | Oba punkty na tym samym cyklu zewnętrznym | 4 |
| `EEab` | Punkty na różnych cyklach zewnętrznych | 3, gdy $t\ge7$ |

W pierwszym wierszu przez odwrócenie ścieżki możemy przyjąć, że
zewnętrzną blokadę ma 5. Zostają cztery wartości $1\le i\le4$
i cztery pary $a,b$. W drugim wierszu końce mają tę samą barwę,
więc wspólny cykl musi mieć zapis $C_5=(c,0,y,5,d)$.
Przez jednoczesne odwrócenie ścieżki i tego cyklu możemy przyjąć
$x_c\ge x_d$. Sprawdzamy wszystkie cztery pary $a,b$.
W ostatnim wierszu przez odwrócenie ścieżki możemy wybrać
$a+b\le1$, bo para $(a,b)$ przechodzi na $(1-b,1-a)$.

W przypadku `JJ` stosujemy
[034, (1)](../034-sciezka-trzy/README.md) dla sześciu cykli.
Przekroczenie progu wymaga
$$
\sum_{k=0}^5 e_{C_k}-5M-(t-6)\delta>0.
$$
Punkt $c$ wyróżniamy przy odwzorowaniu na trzy punkty obok $S,S'$,
jak w [034, §3](../034-sciezka-trzy/README.md).

W pozostałych przypadkach przyjmijmy $V=\{5\}$ w `iE`
i $V=\{0,5\}$ w `EE`. Dla każdego $v\in V$ stosujemy
[037](../037-oplaty/README.md) do innego cyklu blokującego $v$.
Przekroczenie progu wymaga
$$
\sum_{k=0}^4 e_{C_k}-4M-(t-5-|V|)\delta-\sum_{v\in V} Z(v)>0,
\qquad
Z(v)=\frac12t_v+\beta h_v,
\quad
\beta=\begin{cases}7/20 & t=6,7,\\1/4 & t\ge8.\end{cases}
$$
Na każdym liściu stosujemy wiersze z 031 i [037, §2](../037-oplaty/README.md).
Mnożniki dla kolejnej wartości $t$ można znaleźć szybciej,
zaczynając od podziałów i aktywnych wierszy poprzedniej wartości.
Przy projekcji na trzy punkty dopasowujemy proporcje mas klas
do $L,L,1$ dla nowego $L$. Każdy certyfikat sprawdzamy osobno
w arytmetyce wymiernej.

[Zestaw dla blokad zewnętrznych](zewnetrzne.json.gz) ma 89 drzew,
20 dla $t=6$ i po 23 dla $t=7,8,9$. Spośród 1203 liści
1119 wystarcza sprawdzić przez przedziały, 18 przez przedziały
po dodaniu $F/5000$, a 66 przez odwzorowanie na trzy punkty.
W każdym liściu lewa strona badanej nierówności jest niedodatnia.
To daje sprzeczność i dowodzi lematu.

## 4. Wniosek dla sześciu i siedmiu pięciokątów

W klasach z twierdzenia, przy zmianie liczby pięciokątów na sześć
lub siedem, otrzymujemy odpowiednio
$$
T(6)=24+\frac{25}{76},\qquad T(7)=28+\frac{9}{22}.
$$
Istotnie, jak przy $t=5$ wykluczamy nieparzyste cykle oraz ścieżki
długości 1 i 3. Ścieżkę długości 5 wykluczają §3 i
[040](../040-sciezka-wewnetrzna/README.md) dla obu blokad wewnętrznych.
Ścieżka długości 7 wymaga $t=7$ i wykorzystuje wszystkie pięciokąty,
więc obie blokady są wewnętrzne i znów stosujemy 040.
Dolne granice daje [019](../019-piec/rodzina.md) dla $m=5$
z dodatkowymi pięciokątami dołączanymi w jednym punkcie.

Z katalogu głównego uruchom

    python -B -X utf8 paper/v4.0/data/041-piec-krawedzi/sprawdz.py
