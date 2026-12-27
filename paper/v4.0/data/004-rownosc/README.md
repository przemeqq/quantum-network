# 004 · H3 · Kiedy pakowanie wyznacza dokładną wartość

Badamy warunek równości w [tw. 23 Wang, Cao, Li i Gao](https://arxiv.org/html/2611.37796v1#Thmtheorem23).
Tam podano granicę oraz wystarczający trójpodział. Poniżej wykazujemy
konieczność i opisujemy wszystkie maksymalizujące pseudometryki na wierzchołkach
incydentnych z krawędziami o dodatniej wadze.

## Twierdzenie

W skończonym grafie prostym z wagami $w_e\ge0$ niech $W=\sum_e w_e$.
Proste cykle nieparzyste $C_j$ o długościach $m_j=2k_j+1$ mają współczynniki
$\lambda_j>0$, przy czym $\sum_{j:e\in C_j}\lambda_j\le w_e$ na każdej
krawędzi. Niech $b=\sum_j\lambda_j>0$, $H=W/b$, $x=H-2$.
Zakładamy $H>3$ i $m_j\le 2H-3$ dla wszystkich $j$. Zatem $x>1$ i $k_j\le x$.

$$
\kappa_{\rm P}(G,w)\le W-b+\frac{b^2}{4(W-2b)}.
$$

Równość zachodzi wtedy i tylko wtedy, gdy istnieje podział na trzy klasy
A, B, S o wagach między klasami $(W-2b,b,b)$, odpowiednio dla AB, AS, BS.
Wtedy każda optymalna pseudometryka po utożsamieniu punktów w odległości 0
ma na aktywnych wierzchołkach dokładnie trzy punkty. Ich odległości to
$p=1-1/(4x^2)$ oraz $q=(1+1/(2x))/2$ dwukrotnie. Każdy pakowany cykl
ma jeden wierzchołek w S i pozostałe naprzemiennie w A i B.
Każda krawędź z niewykorzystaną dodatnią wagą łączy A z B.

Przypadek $H=3$ redukuje się do rozkładu ułamkowego na trójkąty. Nie jest
potrzebny w badaniu. Wnioski dla cykli o długości co najmniej 4 nie
korzystają z rozszerzenia na ten przypadek.

## 1. Rozliczenie nierówności

Zapiszmy $D=\max d$ dla całego grafu. Dla pojedynczego cyklu opuśćmy indeks $j$.
Niech $Y$ będzie jego obwodem, $S_0$ sumą odległości wszystkich par na cyklu,
a $R$ sumą dwóch wierszy odległości od dowolnych końców średnicy $P,Q$ do
wszystkich wierzchołków cyklu. Z [lematu 10](https://arxiv.org/html/2611.37796v1#Thmtheorem10)
i [tw. 11](https://arxiv.org/html/2611.37796v1#Thmtheorem11) Wang i in. mamy

$$
g=R-Y-D\ge0,\qquad \Phi=S_0-kY+k(k-1)D\ge0.
$$

Dla $z\ge k$ dajemy każdemu wierzchołkowi cyklu masę 1, a $P,Q$ dodatkowo
po $z-k$. Masy w tym samym punkcie dodajemy. Po rozwinięciu testu mas
otrzymujemy

$$
z\big(Y+(z+2-m)D\big)+\Phi+(z-k)g\ \le\ (z+1/2)^2. \tag{1}
$$

Dla $z=x$ mamy $Y+(H-m)D\le H-1+1/(4x)$. Mnożymy przez $\lambda_j$,
sumujemy i ograniczamy resztę krawędzi przez średnicę. To jest dowód granicy
Wang i in. Warunek wystarczający wynika z
[konstrukcji trzech punktów](../002-cykl/README.md) przy $s=1/(2x)$.

## 2. Co wymusza równość

Maksimum istnieje przez zwartość. W przypadku równości każdy cykl nasyca (1)
dla $z=x$, dla każdej pary średnicowej. Każda krawędź z niewykorzystaną wagą
ma długość $D$. Ponieważ średnia długość cyklu z wagami $\lambda_j/b$ jest
co najwyżej $H<2H-3$, istnieje cykl z $k<x$. Dla niego różniczkujemy w
wewnętrznym punkcie styczności $z=x$ nierówność

$$
Y+(z+2-m)D\le z+1+1/(4z).
$$

Otrzymujemy $D=1-1/(4x^2)=p$. Zatem na każdym cyklu
$Y=(m-2)D+1+1/(2x)$.

Przy równości w teście mas z wektorem $u$ o sumie $M$ zachodzi
$(du)_v\le M/2$ w każdym punkcie, z równością w punktach o masie dodatniej.
Wystarczy dodać małą masę w $v$ i, jeśli $u_v>0$, także odjąć małą masę.
Dla $k<x$ mamy $g=0$ z (1). Gdy $k=x$, to wektor mas jednostkowych na cyklu
nasyca test i daje $R\le m$. Ponieważ $Y+D=m$, ponownie $g=0$.

## 3. Wspólne końce średnicy

Ustalmy $P,Q$ i podzielmy wszystkie odległości przez $D$ w tym akapicie.
Na cyklu piszemy $u_i=d(P,i)/D$, $v_i=d(Q,i)/D$, $h_i=u_i+v_i-1\ge0$.
Suma $J=\sum_i h_i$ wynosi

$$
J=\frac{Y-(m-1)D}{D}=\frac1{2x-1}<1.
$$

Niezależnie przypiszmy każdemu wierzchołkowi barwę A lub B
z prawdopodobieństwami $(1-u_i)/(1-h_i)$ i $(1-v_i)/(1-h_i)$.
Niech $c_{ij}$ oznacza prawdopodobieństwo jednakowych barw na krawędzi $ij$,
a $E=\sum_{ij\in C}c_{ij}-1\ge0$. Zachodzi

$$
\frac{g}{D}\ \ge\ (1-J)
\left(E+\sum_i h_i\sum_{ab\in C:\ i\notin\{a,b\}} c_{ab}\right). \tag{2}
$$

Aby to wykazać, zastosujmy Ptolemeusza do każdej krawędzi,

$$
d(i,j)/D\le u_i v_j+v_i u_j
=1+h_ih_j-(1-h_i)(1-h_j)c_{ij}.
$$

Po zsumowaniu i odjęciu $(1-J)E$ od otrzymanej dolnej granicy na $g/D$
pozostaje

$$
\sum_{ij\in C}(J-h_i-h_j)c_{ij}
 -\sum_{ij\in C}h_i h_j(1-c_{ij}).
$$

Oznaczmy pierwszą sumę przez $T$. Druga jest co najwyżej $JT$.
Sprawdzimy to dla każdego konkretnego wyniku losowania,
gdy $c_{ij}$ oznacza wskaźnik równości barw. Istnieje co najmniej jedna
krawędź jednobarwna $ab$. Pierwsza suma zawiera $J-h_a-h_b$.
Każda krawędź różnobarwna ma co najmniej jeden koniec poza $\{a,b\}$.
Przypiszmy iloczyn do jednego takiego końca $i$. Dostaje on najwyżej
$h_i J$, więc druga suma nie przekracza $J(J-h_a-h_b)\le JT$.
Po uśrednieniu pozostaje co najmniej $(1-J)T$.
Zamiana kolejności sumowania w $T$ daje (2). Ten dowód korzysta tylko
z $J<1$ i działa też przy dodatnim $g$.

Mamy $g=0$, czyli $E=0$. Każde możliwe dwukolorowanie w tym losowaniu ma
dokładnie jedną krawędź jednobarwną. Co najwyżej jeden wierzchołek może mieć
obie barwy z dodatnim prawdopodobieństwem. Istotnie, zmiana takiej barwy
musi przenieść jedyną jednobarwną krawędź na drugą krawędź przy wierzchołku.
Gdyby możliwe były dwie zmiany, obie musiałyby najpierw dotyczyć końców tej
samej krawędzi. Po pierwszej zmianie drugi koniec nie leży już na nowej
krawędzi jednobarwnej. Niezależność pozwalałaby zmienić także jego barwę,
co daje sprzeczność.

Na wybranym cyklu z $k<x$ każdy wierzchołek o barwie ustalonej ma
$d(i,Q)=D$ lub $d(i,P)=D$. W pierwszym przypadku porównajmy wiersz $i$ dla
dwóch nasyconych testów mas o parach $(P,Q)$ i $(i,Q)$. Różnica wynosi
$(x-k)d(i,P)=0$. Zatem $i$ pokrywa się z $P$ w pseudometryce.
Drugi przypadek jest symetryczny. Wszystkie wierzchołki nie mogą być
ustalone, bo wtedy $Y\le(m-1)D$. Pozostaje dokładnie jeden punkt $c$.
Pozostałe wierzchołki tworzą naprzemienną ścieżkę, gdyż obie barwy $c$
muszą dawać dokładnie jedną jednobarwną krawędź. Łączne masy testu na
$P,Q,c$ wynoszą $x,x,1$. Stacjonarność w $P,Q$ daje
$d(P,c)=d(Q,c)=x+1/2-xD=q$.

Dla **dowolnej** pary średnicowej $P',Q'$ te same dwa wiersze z punktów
wybranego cyklu utożsamionych z $P,Q$ dają

$$
d(P,P')+d(P,Q')=d(Q,P')+d(Q,Q')=D.
$$

Jeśli $a=d(P,P')/D$ i $b'=d(Q,P')/D$, to z Ptolemeusza
$1\le a(1-b')+(1-a)b'\le1$. Równość wymusza
$(a,b')=(0,1)$ lub $(1,0)$. Każda para średnicowa łączy zatem te same
dwie klasy zerowej odległości, również poza wybranym cyklem.

## 4. Domknięcie

Na każdym cyklu działają teraz (2) i jednoznaczność pary średnicowej.
Wierzchołek o ustalonej barwie ma jedną z odległości do $P,Q$ równą $D$,
więc leży w A lub B. Ponieważ $Y>(m-1)D$, dokładnie jeden wierzchołek ma
obie barwy z dodatnim prawdopodobieństwem. Każdy z jego dwóch wyborów
pozostawia jedną krawędź jednobarwną, więc reszta jest naprzemienna. Wiersze
testu o masach $x,x,1$ umieszczają wyjątkowy punkt $c'$ w odległości $q$
od obu klas. Test z pierwszego cyklu, oceniony w $c'$, daje

$$
2xq+d(c,c')\le x+1/2=2xq.
$$

Stąd $d(c,c')=0$. Otrzymaliśmy wspólną klasę S. Każdy cykl zużywa po
jednej krawędzi AS i BS. Cała pozostała waga przypada na AB. To dowodzi
konieczności dla dowolnych wag, również przy nakładaniu się cykli i w różnych
składowych grafu.
