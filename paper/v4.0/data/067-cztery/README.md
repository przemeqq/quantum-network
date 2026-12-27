# 067 · Pakowanie cykli dowolnych długości od $W/b=4$

## 1. Wynik

Niech $G$ będzie skończonym grafem prostym z nieujemnymi wagami krawędzi
$w_e$ o sumie $W$. Dla dowolnych prostych cykli nieparzystych $C_j$
o długościach $m_j=2k_j+1$ przyjmijmy wagi $\lambda_j>0$ takie, że
$\sum_{j:e\in C_j}\lambda_j\le w_e$ na każdej krawędzi.
Oznaczmy $b=\sum_j\lambda_j>0$.

**Twierdzenie.** Jeżeli $W/b\ge4$, to
$$
\boxed{\displaystyle \kappa_{\rm P}(G,w)\le W-b+\frac{b^2}{4(W-2b)}.} \tag{1}
$$
Równość zachodzi wtedy i tylko wtedy, gdy istnieje trójpodział A, B, S
z wagami między klasami $(W-2b,b,b)$ dla odpowiednio AB, AS, BS.
Wtedy $\operatorname{MaxCut}(G,w)=W-b$ i każda optymalna pseudometryka,
po utożsamieniu odległości zerowych i pominięciu wierzchołków bez
krawędzi o dodatnich wagach, ma trzy punkty o odległościach
$1-s^2,(1+s)/2,(1+s)/2$, gdzie $s=b/(2(W-2b))$.

Nie ma ograniczenia najdłuższego cyklu. To poprawia próg $17/4$
z [063](../063-dlugosci/README.md) i uzupełnia
[twierdzenie 23 Wang, Cao, Li i Gao](https://arxiv.org/html/2611.37796v1#Thmtheorem23).
Pozostały zakres $3<W/b<4$ obejmuje późniejszy
[wynik bez ograniczenia długości](../072-dowolne-wagi/README.md).

## 2. Trzy punkty kontrolują wszystkie cykle

Używamy dopuszczalnych tabel z [002](../002-cykl/README.md).
Niech średnica tabeli wynosi $D=1-s^2>0$. Piszemy
$$
p=d/D,\qquad H=\frac{s}{1-s},\qquad U=\frac{1+H}{2}.
$$
Na cyklu długości $m$ o obwodzie $Y$ w skali $d$ niech $e=Y/D-(m-1)$.

**Lemat.** Przypuśćmy, że $0<s<1/2$ i w tabeli istnieją punkty $P,Q,S$
z $p_{PQ}=1$, $p_{PS}=p_{QS}=U$. Wtedy dla każdego cyklu nieparzystego
$$
 e\le H.
$$
Przy równości jeden wierzchołek pokrywa się z S, a pozostałe
naprzemiennie z P i Q w ilorazie przez odległość zero.

**Dowód.** Dla $a=1/(2s)$ test mas $a,a,1$ na $P,Q,S$ jest nasycony
na mocy tożsamości z 002. Dopisanie małej masy w punkcie $i$ daje
$$
 a(d_{iP}+d_{iQ})+d_{iS}\le a+1/2.
$$
Połóżmy $h_i=p_{iP}+p_{iQ}-1\ge0$. Ponieważ $a=U/H$,
$$
p_{iS}\le U(1-h_i/H),\qquad 0\le h_i\le H.
$$
Dodajmy nierówności Ptolemeusza dla krawędzi $ij$ z $PS$ i $QS$.
Po wstawieniu tej górnej granicy mamy
$$
2p_{ij}\le (1+h_i)(1-h_j/H)+(1+h_j)(1-h_i/H).
$$
Niech $J=\sum_{i\in C}h_i$. Po zsumowaniu po cyklu i zastosowaniu
[lematu 10 Wang i in.](https://arxiv.org/html/2611.37796v1#Thmtheorem10)
w postaci $g/D=J-e\ge0$ z [004, (1)](../004-rownosc/README.md)
dostajemy dwie granice
$$
 e\le J,\qquad
 e\le1-\frac{1-H}{H}J-\frac1H\sum_{ij\in C}h_i h_j. \tag{2}
$$
Dla $J\le H$ wystarcza pierwsza, dla $J\ge H$ druga. W razie
równości $J=H\in(0,1)$, $g=0$ i $h_i h_j=0$ na każdej krawędzi.

Stosujemy [004, (2)](../004-rownosc/README.md). Barwy losujemy
niezależnie, a $c_{ij}$ oznacza prawdopodobieństwo zgodnych barw.
Przy $g=0$ mamy $\sum_{ij\in C}c_{ij}=1$ i dla każdego $h_i>0$
wszystkie krawędzie o $c_{jk}>0$ są incydentne z $i$.
Co najmniej jedna taka krawędź istnieje. Wszystkie dodatnie $h_i$
leżą więc na jej końcach, a sąsiednie nie mogą być oba dodatnie.
Zatem dokładnie jedno $h_i$ jest dodatnie i wynosi $H$.
Z oszacowania na $p_{iS}$ mamy $p_{iS}=0$.

Na każdej krawędzi zachodzi równość w użytej sumie nierówności
Ptolemeusza. Na ścieżce po usunięciu $i$ mamy więc $p_{jk}=1$.
Dla jej końców każdej krawędzi $h_j=h_k=0$. Stąd
$$
1=p_{jk}\le p_{jP}(1-p_{kP})+(1-p_{jP})p_{kP}\le1.
$$
Równość wymusza $(p_{jP},p_{kP})=(0,1)$ albo $(1,0)$, czyli oba
punkty pokrywają się odpowiednio z $P,Q$ lub $Q,P$. To kończy dowód.

## 3. Jednostajna granica przy mniejszych średnicach

Dla $1/4<s<1/2$ i każdego całkowitego $k\ge2$ pokażemy
$$
 e<E_k(s)=H+(k-1)\frac{(2s-1/2)^2}{D}
 \qquad(m=2k+1). \tag{3}
$$
Przy $k=1$ mamy $e\le H$ z [004, (1)](../004-rownosc/README.md)
dla parametru $a=1/(2s)$. Przy $k=2$ ten sam wzór z parametrem 2
daje $e\le M_2=H+(2s-1/2)^2/(2D)<E_2(s)$, gdzie
$$
 M_v=\frac{(v+1)s^2+1/(4v)}D,\qquad
 M_v-H=\frac{s^2}D\frac{(v-a)^2}{v}.
$$

Niech $k\ge3$. Przy $s\le0{,}327$ stosujemy
[065](../065-dodatkowe-przedzialy/README.md) z $E_3(s)$.
W pierwszym wierszu $M_2<E_3(s)$ dla $s>1/4$. W pozostałych
wierszach iloraz $(v-a)/(2-a)$ dla $v>2$ maleje ściśle ze wzrostem $s$.
Początek każdego z tych przedziałów obejmuje poprzedni wiersz.
Stąd $e<E_3(s)\le E_k(s)$.

Przy $s\ge0{,}327$ dla $k=3,4$ tezę daje
[066](../066-krotkie/README.md). Dla $k\ge5$ ten sam dowód
daje $e<E_5(s)\le E_k(s)$ od $s=0{,}360$.
W pozostałym zakresie wystarczą trzy wiersze z
[058](../058-srednica-ogolna/README.md), w których $e\le M_v$.

| Początek $s$ | Koniec $s$ | $v$ |
|---:|---:|---:|
| 0,327 | 0,335 | 2,93 |
| 0,335 | 0,345 | 3,25 |
| 0,345 | 0,360 | 3,48 |

Na lewym końcu każdego z nich $(v-a)^2<4v(2-a)^2$.
Z tej samej monotoniczności mamy $M_v<E_5(s)$ w całym wierszu.
To dowodzi (3).

## 4. Dowód twierdzenia

Niech $z=W/b-2\ge2$. Jak w [063, §2](../063-dlugosci/README.md)
przy $D>0$ i średniej z wagami $\lambda_j/b$ mamy
$$
 2\mathbb E k\le z+1,\qquad
 \sum_{ij}w_{ij}d_{ij}\le bD(z+1+\mathbb E e).
$$
Wystarczy $\mathbb E e\le M_z$, bo $bD(z+1+M_z)=W-b+b/(4z)$.
Przy $D=0$ nierówność (1) jest ścisła.

* Dla $s\le1/4$ mamy $e\le H\le M_z$ z [051](../051-srednica/README.md).
* Dla $s\ge1/2$ mamy $e\le1<M_z$.
* Przy $1/4<s<1/2$ z (3) mamy
  $$
  \mathbb E e<H+\frac{s^2}D\frac{z-1}2(2-a)^2\le M_z.
  $$
  Pierwsza nierówność pozostaje ścisła także przy samych $k=1$,
  bo $a<2$. Druga wynika z monotoniczności
  $(v-a)^2/(v(v-1))$ na $v\ge2$, jak w [063, (3)](../063-dlugosci/README.md).

Przy równości $s=1/(2z)\le1/4$, każdy cykl dodatniej wagi spełnia
$e=H$, a reszta krawędzi o niewykorzystanej wadze ma długość $D$.
Istnieje cykl o $k<z$, gdyż $\mathbb E k\le(z+1)/2<z$.
Stosujemy [004, §§2–3](../004-rownosc/README.md) tylko do tego cyklu,
który nasyca test (1) z 004 dla każdej pary średnicowej.
Dostajemy trzy punkty z §2 i jedyność pary średnicowej w ilorazie.
Lemat z §2 stosujemy teraz do wszystkich pakowanych cykli, niezależnie
od ich długości. Każdy daje po jednej krawędzi AS i BS. Pozostałe
krawędzie oraz niewykorzystana waga łączą A z B. To daje podany profil.
W drugą stronę wystarczy tabela z 002. Każde cięcie traci co najmniej
$b$ przez cykle w pakowaniu, a cięcie B przeciwko A i S traci dokładnie $b$.

## 5. Zastosowania

Przykłady z [063, §3](../063-dlugosci/README.md) z dwiema długościami
działają dla każdego $W/b\ge4$ i dowolnie dużego nieparzystego
$m>2W/b-3$. W (1) można wziąć $b=\min(\omega,W/4)$ dla największej
wagi ułamkowego pakowania $\omega$. Jeżeli $W>0$ i $\omega=0$, korzystamy
z $d\le1$. Przy $\omega>0$ ewentualnie skalujemy pakowanie.
Prawa strona (1) maleje z $b$ w tym zakresie.

W [056](../056-parzyste/README.md) wykonujemy z każdego bloku
pakowania o wadze $\lambda$ wybór dwóch rozłącznych krawędziowo
cykli nieparzystych o wagach $\lambda$. Wystarczy, że graf bloku ma
parzyste stopnie i parzystą liczbę krawędzi oraz nie jest dwudzielny.
Po usunięciu jednego
cyklu nieparzystego pozostają stopnie parzyste i nieparzysta liczba
krawędzi, więc jest drugi taki cykl. To daje $b=2\nu$ i $W/b\ge4$.
Nie trzeba już rozróżniać kwadratów od pozostałych długości.
Można nawet rozkładać na cykle **różnych długości parzystych**.
Nadal $\nu\le t/2$, bo pojedynczy cykl jest dwudzielny, i $W\ge4t$.
Otrzymujemy
$$
\kappa_{\rm P}(G)\le W-2\nu+\frac{\nu^2}{W-4\nu}.
$$
Przy $\nu=0$ wystarczy $d\le1$, a równość wymaga dwudzielności
jak w [003](../003-parzyste/README.md). Przy równości dla $\nu>0$
liczba $\nu$ jest całkowita, gdyż $W$ i wszystkie cięcia mają
parzystą wielkość. Dla dowolnej listy $t$ długości parzystych i dowolnego
$\nu\in\mathbb Z$ z $0\le2\nu\le t$ otrzymujemy równość na spójnym grafie.
Wystarczy podzielić $2\nu$ cykli na pary. Dla długości $n,n'$ budujemy
cztery drogi długości $1,n-1,2,n'-2$ o wspólnych końcach jak w
[003](../003-parzyste/README.md). Tylko pierwsze końce par utożsamiamy,
dołączając w tym wierzchołku pozostałe cykle. Każda para jest przeszkodą.
Usunięcie jednego cyklu z każdej pary daje graf dwudzielny. Stąd optymalna
waga wynosi $\nu$, a wspólny profil daje równość. Przy $\nu=0$ cykle
dzielą wyłącznie jeden wybrany wierzchołek i mają wspólne dwukolorowanie.

[Sprawdzian](sprawdz.py) kontroluje przejścia między oszacowaniami,
przykłady równości i tożsamości w dowodzie lematu. Osobne certyfikaty
nierówności w przedziałach zawierają 051, 054, 058, 065 i 066.
