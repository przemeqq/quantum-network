# 066 · Ścisłe oszacowania dla siedmiokąta, dziewięciokąta i pięciu kolejnych krawędzi

Niech $D=1-s^2>0$ będzie średnicą dopuszczalnej pseudometryki
z [045](../045-wzor/README.md), a $Y$ obwodem cyklu nieparzystego
długości $m$. Połóżmy
$$
e=Y/D-(m-1),\qquad
E_k(s)=\frac{s}{1-s}+(k-1)\frac{(2s-1/2)^2}{1-s^2}.
$$

**Twierdzenie.** W każdym z poniższych zakresów zachodzi $e<E_k(s)$.

| Długość $m$ | $k$ | Zakres $s$ |
|---|---:|---|
| 7 | 3 | $[.327,1)$ |
| 9 | 4 | $[.327,1)$ |
| dowolna nieparzysta od 5 | 5 | $[.360,1)$ |

W ostatnim wierszu współczynnik $k-1=4$ działa niezależnie od długości.
Dowód wykorzystuje [certyfikat](certyfikat.json) sprawdzany przez
[program](sprawdz.py) na ułamkach i liczbach całkowitych.
Uruchom z katalogu głównego

    python -B -X utf8 paper/v4.0/data/066-krotkie/sprawdz.py

Wystarczy Python od wersji 3.10 z biblioteką standardową.

## 1. Zakresy sprawdzenia

Dla $m=2k+1$ nierówność jest równoważna
$$
Y<T_k(s)=2k+(k-1)/4-(2k-3)s(1-s).
$$
Dla $k=3,4$ można ograniczyć tabelę do wierzchołków cyklu.
Nowa średnica $D'=1-(s')^2$ jest co najwyżej $D$.
Jeżeli $s'\ge1/2$, wystarcza $Y\le3m/4<T_k(1/2)\le T_k(s)$.
W przeciwnym razie $s\le s'<1/2$ i $T_k(s')\le T_k(s)$.
Możemy więc w tych dwóch przypadkach przyjąć, że $D$ jest średnicą
na cyklu, i używać odpowiedniego $s$.

* Dla $k=3$ i $s\ge.382$ w [004, (1)](../004-rownosc/README.md)
  bierzemy $z=3$. Mamy $e\le M_3(s)<E_3(s)$, bo
  $(3s-1/2)^2<6(2s-1/2)^2$.
* Dla $k=4$ od $s=.402$ wystarcza $e\le1<E_4(s)$.
* Dla $k=5$ zachowujemy średnicę całej tabeli. Od $s=.389$ mamy
  $e\le1<E_5(s)$.

Pozostają przedziały $[.327,.382]$, $[.327,.402]$ oraz $[.360,.389]$.
Przypuśćmy, że $e\ge E_k(s)$.

## 2. Kolory i pozycje

W skali $p=d/D$ wybieramy parę średnicową $P,Q$, $p_{PQ}=1$.
Niech $\ell_i,w_i$ będą mniejszą i większą odległością od $P,Q$,
$h_i=\ell_i+w_i-1$, $\kappa=s^2/(1-s^2)$. Dajemy barwę 0 punktom
bliższym $P$ i barwę 1 punktom bliższym $Q$. Remisy można rozstrzygać
dowolnie. Na krawędzi jednobarwnej $ij$ jak w [058, §1](../058-srednica-ogolna/README.md)
$$
p_{ij}\le f_\kappa(p_{ij}),\qquad
f_\kappa(v)=\frac12\left(1+\frac{25\kappa/4+1-v}{3}\right)^2 .
$$
Krawędź jednobarwna przy $P$ lub $Q$ ma też długość najwyżej
$1/[2(1-s)]$ z [005, (6)](../005-nieparzyste/README.md).

Program dzieli każdy przedział na części $[a,b]$ długości $.001$.
Na nich $E_k$ rośnie. Jeżeli $E_k(a)\ge1$, wystarcza $e\le1$
dla $s>a$. Przy $s=a$ punkt ten należy też do poprzedniego
przedziału o $E_k$ na lewym końcu mniejszym od 1, gdy zachodzi równość.
Dla $E=E_k(a)<1$ sprawdzamy $f_{\kappa(b)}(v)<v$ dla
$$
v=\begin{cases}
\min((4+E)/5,\ (2+E-1/[2(1-b)])/2)& k=3,\\
(2+E)/3& k=4,5.
\end{cases}
$$
Wtedy $p_{ij}<v$ dla każdej krawędzi jednobarwnej, bo $f_\kappa$
maleje względem argumentu i rośnie względem $\kappa$.

Suma strat $1-p_{ij}$ na wszystkich krawędziach wynosi $1-e\le1-E$.
Liczba krawędzi jednobarwnych jest nieparzysta. Dla $k=4,5$ trzy takie
krawędzie przekraczałyby budżet strat, więc jest dokładnie jedna.
Dla $k=3$ wykluczone jest pięć, a przy trzech żadna nie może dotykać
$P$ ani $Q$.

Przy $k=3,4$ numerujemy wierzchołki kolejno od $P=0$, a $Q$ ma indeks
$d\in\{1,\ldots,k\}$ po ewentualnej zmianie kierunku.
Program generuje wszystkie możliwe ciągi barw $c$ spełniające te warunki.
Z dwóch równoważnych ciągów $c_i$ oraz $1-c_{(d-i)\bmod m}$ wystarczy
leksykograficznie mniejszy. Drugi odpowiada odbiciu i zamianie końców
średnicy. Daje to osiem przypadków dla $k=3$ i dziesięć dla $k=4$.

Przy $k=5$ oznaczamy $P,Q$ indeksami 0 i 1. Zachowujemy tylko pięć
kolejnych krawędzi, z jednobarwną w środku. Wierzchołki tych krawędzi
dostają indeksy od 2 do 7 wzdłuż cyklu. Po ewentualnej zamianie $P,Q$
mają barwy $0,1,0,0,1,0$. Pozostałe krawędzie szacujemy przez 1.
Wszystkie wystąpienia można traktować jako osobne indeksy.
Przy $m=5$ pierwszy i ostatni indeks ścieżki wskazują ten sam punkt.
Również końce średnicy mogą powtarzać się na ścieżce. W tabeli oznacza
to odległość zero i dodawanie mas w pokrywających się punktach.

## 3. Nierówności liniowe

Zmienne to wszystkie odległości $p_{ij}\in[0,1]$ dla $i<j$ oraz
$\kappa\in[\kappa(s_0),\kappa(s_1)]$, gdzie $s_0,s_1$ są końcami
pełnego przedziału z §1. Niech $B$ będzie zbiorem zachowanych krawędzi,
czyli całego cyklu lub pięciu kolejnych krawędzi. Wtedy
$$
\sum_{ij\in B}p_{ij}-(|B|-1)\ge e\ge E_k(s).
$$
Jako funkcja $\kappa$ ostatnia wielkość ma postać
$$
\frac{k-1}{4}+\frac{17k-13}{4}\kappa-(2k-3)\sqrt{\kappa(1+\kappa)}.
$$
Jest wypukła, ponieważ pierwiastek jest wklęsły. Używamy jej stycznych
w pięciu punktach odpowiadających $t=s_0+j(s_1-s_0)/4$, $0\le j\le4$.
Prawą stronę można więc zastąpić przez
$$
\frac{k-1}{4}-\frac{(2k-3)t}{2}
+\left(\frac{17k-13}{4}-\frac{2k-3}{2}(t+1/t)\right)\kappa .
$$

Następne wiersze wyrażają $p_{0d}\ge1$, trójkąty, barwy przez
porównanie odległości do $0,d$, a także $h_i\le s_1/(1-s_1)$
i $h_i\le(z+1)\kappa+(1+\kappa)/(4z)$ dla $z=1/(2t)$, gdy
$t=s_0,(s_0+s_1)/2,s_1$. Ostatnia nierówność wynika z
$h_i\le s/(1-s)\le M_z(s)$.
Kolejne wiersze to testy mas
$$
4\sum_{i<j}u_i u_j p_{ij}\le(1+\kappa)(\sum_i u_i)^2,\qquad u_i\ge0.
$$
Numerujemy testy dla wszystkich wektorów zer i jedynek z co najmniej
trzema jedynkami. Inne wektory mas są podane wprost w certyfikacie.

## 4. Ptolemeusz i sprawdzenie drzew

Dla każdego czworokąta są trzy iloczyny odległości na rozłącznych
parach. Każdy jest co najwyżej sumą dwóch pozostałych.
W danym węźle drzewa zmienne należą do przedziałów. Dla czynników
$x,y$ i końców ich przedziałów $u,v$ mamy
$$
xy=uy+vx-uv+(x-u)(y-v).
$$
W iloczynie po lewej stronie Ptolemeusza bierzemy dwa dolne lub
dwa górne końce. Otrzymujemy dolną granicę liniową. Po prawej
stronie w każdym iloczynie bierzemy jeden dolny i jeden górny koniec,
co daje granicę górną. Osiem możliwości jest numerowanych trzema bitami.

Certyfikat zawiera drzewo dla każdej pary $d,c$ oraz drzewo
`path` dla $k=5$. Numery wierszy zaczynają się od zera, zgodnie
z kolejnością w funkcji `verify`. Węzeł $[j,L,R]$ dzieli przedział
$j$-tej odległości dokładnie w połowie, następnie sprawdzamy obie części.
Liść to lista par [numer wiersza lub wektor mas, dodatni mnożnik całkowity].
Wszystkie wiersze są zapisane z zerem po prawej stronie i znakiem
$\le$. Program sumuje ich lewe strony z podanymi mnożnikami. Wymaga,
by minimum tej funkcji afinicznej na całym prostopadłościanie było
**ściśle dodatnie**. Minimum liczy przez wybór odpowiedniego końca
przedziału dla każdego współczynnika. Dowodzi to sprzeczności w liściu.

Do znalezienia podziałów i mnożników użyto programowania liniowego.
Sprawdzenie dowodu nie korzysta z solvera ani z tolerancji numerycznej.
Łącznie sprawdzamy 64 liście dla $k=3$, 200 dla $k=4$ i 105 dla $k=5$.
