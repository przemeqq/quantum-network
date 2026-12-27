# 002 · H1 · Pojedynczy cykl

Przyjmujemy skończony graf prosty z wagą 1 na każdej krawędzi. Maksymalizujemy
sumę odległości po krawędziach. Dozwolone są pseudometryki z nierównością
Ptolemeusza i testem $4\sum_{i<j} w_i w_j d_{ij}\le(\sum_i w_i)^2$ dla
dowolnych nieujemnych mas. Dwie masy równe 1 dają $d_{ij}\le 1$.

Wynik znany z [Wang i in., tw. 13 i wniosek 17](https://arxiv.org/html/2611.37796v1#Thmtheorem17)
ma następującą postać dla $n\ge4$.

| Długość | MaxCut | $\kappa_{\rm P}$ | Nadwyżka |
|---|---:|---:|---:|
| Parzysta | $n$ | $n$ | $0$ |
| Nieparzysta | $n-1$ | $n-1+1/[4(n-2)]$ | $1/[4(n-2)]$ |

W cyklu parzystym wystarczą dwa punkty odległe o 1, użyte naprzemiennie.
Kwadrat daje 4. Dla dowolnego parzystego cyklu spłaszczenie tensora między
stronami tej dwudzielności jest macierzą permutacji rozmiaru $q^n$, gdzie
$q$ oznacza wymiar każdej krawędzi. Rozwinięcie po wszystkich indeksach daje
tyle samo składników. Wynik geometryczny zgadza się z wykładnikiem rangi.

W nieparzystym cyklu naprzemienne cięcie gubi jedną krawędź. Niech
$n=2k+1$, $x=n-2$. Jeden wierzchołek umieszczamy w punkcie S, pozostałe
naprzemiennie w A i B. Wybieramy $d_{AB}=1-s^2$, $d_{AS}=d_{BS}=(1+s)/2$.
Te trzy odległości spełniają nierówności trójkąta dla $0\le s\le1/2$.
Każda czwórka powtarza punkt, więc zachodzi nierówność Ptolemeusza.
Dla mas $a,b,c$ różnica prawej i lewej strony testu masy wynosi
$(c-s(a+b))^2+(1-s^2)(a-b)^2$. Stąd

$$
Y=x(1-s^2)+1+s=n-1+\frac{1}{4x}-x\left(s-\frac{1}{2x}\right)^2.
$$

Aby wykazać górną granicę dla wszystkich dopuszczalnych odległości, oznaczmy
sumę po wszystkich parach przez $S_0$, średnicę przez $D$, a sumę odległości
od obu końców średnicy do wszystkich wierzchołków przez $R$. Lemat 9 i tw. 11
Wang i in. dają $R\ge Y+D$ i $S_0\ge kY-k(k-1)D$. Dodanie po $k-1$ jednostek
masy na końcach średnicy do mas jednostkowych daje

$$
xY\le S_0+(k-1)R+(k-1)^2D\le (2n-3)^2/4.
$$

W przykładzie równość zachodzi przy $s=1/(2x)$. To odtworzenie dowodu z
literatury. W szczególności dla $C_5$ dostajemy $49/12$, dla $C_7$ wynik
$121/20$. Przy nieparzystym $n$ nadwyżka to
$1/(4n)+1/(2n^2)+O(n^{-3})$. Na całym ciągu długości nie ma jednej
niezerowej stałej przy $1/n$.

Z katalogu głównego uruchom `python -B paper/v4.0/data/002-cykl/check_cycle.py`.
Program oblicza MaxCut metodą programowania dynamicznego i sprawdza wzory dla
$4\le n\le31$. Porównuje przykłady z granicą analityczną. Nie maksymalizuje
numerycznie po przestrzeni wszystkich pseudometryk.
