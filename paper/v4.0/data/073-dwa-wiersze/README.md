# 073 · Dwa wiersze z dowolnej pary

## 1. Twierdzenie

Niech $A,B$ będą dowolnymi punktami pseudometryki ptolemejskiej,
$r=d(A,B)$ i niech $C=(v_0,\dots,v_{m-1})$ będzie listą nieparzystej
długości $m\ge3$. Dopuszczamy powtórzenia. Indeksy liczymy modulo $m$.
Niech $Y=\sum_i d(v_i,v_{i+1})$ oraz $D\ge r$.
Wystarczy założyć, że $d(v_i,v_{i+1})\le D$ dla każdego $i$. Wówczas
$$
\boxed{\displaystyle
R=\sum_i\big(d(A,v_i)+d(B,v_i)\big)\ge Y+\max(0,2r-D).}\tag{1}
$$
Przy $D/2<r<D$ nierówność jest ścisła.
Nie zakładamy testu masy ani ograniczenia pozostałych odległości przez $D$.

[Formalizacja w Lean](Rows.lean) obejmuje wszystkie nieparzyste
długości w skali $r=1$, $1\le D<2$. Dla $m\ge5$ stosuje krótszy
dowód z §5 przy założeniu, że także odległości od $A,B$ do pozycji
listy nie przekraczają $D$.

Gdy $r=D$ i $D$ jest średnicą całej przestrzeni, otrzymujemy
[lemat 10 Wang, Cao, Li i Gao](https://arxiv.org/html/2611.37796v1#Thmtheorem10).
Gdy $A$ lub $B$ należy do listy, ich lemat 9 daje mocniejsze
$R\ge Y+r$ bez założenia Ptolemeusza.
Poniższy dowód używa porównania znaków wzdłuż cyklu.
Poza nierównościami trójkąta stosujemy Ptolemeusza tylko dla czwórek
$A,B,v_i,v_{i+1}$.

## 2. Nierówności dla jednej pozycji

Sumowanie trójkątów raz przez $A$, a drugi raz przez $B$ daje
$R\ge Y$, co wystarczy przy $2r\le D$. Dalej dzielimy wszystkie
odległości i granicę $D$ przez $r$, tak że $r=1$. Niech
$$
\eta=D-1\in[0,1),\quad \alpha=1-\eta,\quad
u_i=d(A,v_i),\quad w_i=d(B,v_i),\quad
x_i=u_i-w_i,\quad h_i=u_i+w_i-1.
$$
Mamy $h_i\ge0$ i $|x_i|\le1$. Dla krawędzi $e=ij$ listy piszemy
$$
s_e=(u_i+w_i+u_j+w_j)/2-d(v_i,v_j),\qquad S=\sum_e s_e=R-Y.
$$
Z trójkąta, ograniczenia długości krawędzi oraz
$d(v_i,v_j)\le u_iw_j+w_iu_j$ otrzymujemy kolejno
$$
2s_e\ge |x_i+x_j|,\qquad
2s_e\ge h_i+h_j-2\eta,\qquad
2s_e\ge1+x_ix_j-h_ih_j. \tag{2}
$$

Przyjmijmy $S\le\alpha$. Dla ustalonej pozycji $i$ niech $L$
oznacza sumę $s_e$ na obu przyległych krawędziach.
Pozostałe krawędzie tworzą nieparzystą ścieżkę. Naprzemienne
sumowanie $x_j+x_{j+1}$ na tej ścieżce daje
$|x_{i-1}+x_{i+1}|\le2(S-L)$. Ponadto
$h_{i-1}+h_{i+1}\le2L+4\eta-2h_i$.
Sumując ostatnią nierówność (2) na obu przyległych krawędziach,
dostajemy
$$
(1+h_i)S\ge1+h_i^2-2\eta h_i+(1-|x_i|+h_i)(S-L).
\tag{3}
$$
Ostatni składnik jest nieujemny. Stąd
$(h_i-1)(h_i-\eta)\le0$, czyli $\eta\le h_i\le1$.

## 3. Zmiana skali i suma po cyklu

Połóżmy
$$
H_i=(h_i-\eta)/\alpha,\quad X_i=x_i/\alpha,\quad
b_e=s_e/\alpha,\quad B_0=\sum_e b_e\le1,\quad
y_e=(X_i+X_j)/2.
$$
Z (2) mamy $H_i\ge0$, $H_i+H_j\le2b_e$, $|y_e|\le b_e$ oraz
$$
2b_e\ge1+X_iX_j-H_iH_j
+\eta\big((1-H_i)(1-H_j)-X_iX_j\big). \tag{4}
$$
Suma nawiasów przy $\eta$ jest dodatnia. Istotnie,
$\sum_i H_i\le B_0$ i $\sum_e X_iX_j\le\sum_e y_e^2\le B_0^2$,
więc jej dolna granica to $m-2B_0-B_0^2\ge0$.
Równość wymagałaby $m=3$, $B_0=1$, $\sum_i H_i=1$
i $\sum_e b_e^2=B_0^2$. Wtedy tylko jedna krawędź ma dodatnie
$b_e$, a dwie pozostałe wymuszają $H_i=0$ na wszystkich pozycjach.

Udowodnimy niżej
$$
-\sum_{e=ij}X_iX_j+\sum_{e=ij}H_iH_j\le(m-2)B_0^2. \tag{5}
$$
Sumując (4), dostajemy $2B_0\ge m-(m-2)B_0^2\ge2$,
z pierwszą nierównością ścisłą przy $\eta>0$. Zatem $S\le\alpha$
jest możliwe wyłącznie przy $\eta=0$ i $S=\alpha$. Przywrócenie
skali daje (1) i zapowiedzianą ścisłość.

## 4. Dowód (5)

Dla każdej krawędzi $e$ weźmy wektor znaków $\sigma_e$,
który wynosi $+1$ na obu jej końcach i zmienia znak
na każdej innej krawędzi. Wtedy
$$
X=\sum_e y_e\sigma_e,\qquad
-\sum_{e=ij}X_iX_j=\sum_i X_i^2-2\sum_e y_e^2 .
$$
Pierwszą równość sprawdzamy przez wzięcie średniej sąsiadów
na każdej krawędzi. Takie średnie jednoznacznie wyznaczają wektor,
bo wektor zmieniający znak na każdej krawędzi nieparzystego cyklu
musi znikać. Zatem w formie kwadratowej po prawej stronie
współczynniki $y_e^2$ wynoszą $m-2$.
Iloczyn skalarny dwóch różnych kolumn ma moduł $|m-2j|$,
gdzie $j$ jest odległością cykliczną indeksów ich krawędzi.
Iloczyn znaków zmienia się bowiem dokładnie na tych dwóch
krawędziach, rozdzielających $j$ pozycji od pozostałych $m-j$.

**Dla $m\ge5$.** Iloczyn kolumn ma moduł co najwyżej $m-2$,
a dla krawędzi bez wspólnego końca najwyżej $m-4$. Zatem
$$
-\sum_{e=ij}X_iX_j\le(m-2)B_0^2
-4\sum_{\substack{e<f\\e\cap f=\varnothing}} b_e b_f.
$$
Zapiszmy $b_i$ dla krawędzi między pozycjami $i,i+1$.
Ponieważ wszystkie $H_i$ są nieujemne, mamy
$H_iH_{i+1}\le4b_{i-1}b_{i+1}$. W każdej takiej parze krawędzie
nie mają wspólnej pozycji na liście i żadna para się nie powtarza.
Dowodzi to (5).

**Dla $m=3$.** Różne kolumny mają iloczyn skalarny $-1$.
Forma $\sum_e y_e^2-2\sum_{e<f}y_ey_f$ jest wypukła w każdej
zmiennej osobno, więc wystarczy oszacować ją na rogach $y_e=\pm b_e$.
Co najmniej dwa znaki są zgodne. Stąd
$$
-\sum_{e=ij}X_iX_j\le B_0^2-4\min_{e<f}b_e b_f.
$$
Jeżeli dwie krawędzie o najmniejszych wagach to $ij,jk$, mamy
$\sum_{e=ab}H_aH_b=(H_i+H_j)(H_j+H_k)-H_j^2\le4b_{ij}b_{jk}$.
To kończy dowód.

## 5. Krótszy dowód dla średnicy i co najmniej pięciu pozycji

Załóżmy dodatkowo $u_i,w_i\le D=1+\eta$ i $m\ge5$.
Wtedy można pominąć §§3–4. W (3) piszemy $b=h_i-\eta\ge0$
i $c=1-|x_i|+\eta\ge b$, gdzie ostatni znak wynika z
$|x_i|+h_i\le1+2\eta$. Przy $S\le\alpha$ mamy
$$
(b+c)L\ge1+h_i^2-2\eta h_i-|x_i|S
\ge b^2+\alpha c\ge (b+c)(b+\alpha)/2.
$$
Ostatnia różnica wynosi $(c-b)(\alpha-b)/2$.
Jeżeli $b+c=0$, to $\eta=0$ i $|x_i|=1$.
Wtedy $S\ge |x_i|=1$ z tożsamości
$2x_i=\sum_{j=0}^{m-1}(-1)^j(x_{i+j}+x_{i+j+1})$, więc $S\ge\alpha$.
Inaczej $L\ge\alpha/2$ przy każdej pozycji. Po zsumowaniu
$2S\ge m\alpha/2>2\alpha$, sprzeczność.

## 6. Ostrość i zastosowanie

W obu punktach granicznych można mieć równość. Przy $r=D>0$
wystarczy lista na dwóch punktach $A,B$ z jedną krawędzią
o długości zero i pozostałymi krawędziami długości $D$.
Przy $r=D/2$ każdy z $m$ różnych punktów listy umieszczamy
w odległości $D/2$ od obu $A,B$, zaś odległości między nimi
wynoszą $D$. Trójkąty zachodzą. Na czwórce z dwoma końcami
iloczyny przeciwległych boków wynoszą $D^2/2,D^2/4,D^2/4$.
Na innych czwórkach różnych punktów wszystkie trzy iloczyny
są równe. Mamy $R=Y=mD$. To samo działa przy $0\le r\le D/2$.
Zatem współczynnika 2 w zapisie $D-2(D-r)$ nie można zmniejszyć.

Przy $r=D/2>0$ równość wymusza $Y=mD$. Istotnie, bez zmiany
skali $s_e=0$ na każdej krawędzi wymusza $x_i+x_{i+1}=0$,
więc $x_i=0$ dzięki nieparzystości. Niech $t_i=u_i=w_i$.
Wtedy $d_e=t_i+t_j>0$, bo $t_i\ge r/2$, oraz
$r d_e\le2t_i t_j\le d_e^2/2\le r d_e$. Zatem $d_e=D$.

W [problemie dwóch cykli](../069-dwa-cykle/README.md)
przy $D=1$ i obwodach $X=2k+1-x$, $Y=2l+1-y$ zastosujmy
(1) do każdej krawędzi pierwszego cyklu i całego drugiego.
Używając zapisu $R$ dla sumy odległości między cyklami, dostajemy
$2R\ge(2k+1)Y+2X-(2k+1)$. Stąd i z zamiany ról cykli
$$
R-lX-kY+2kl-k-l\ge
\max\left\{(l-1)(x-1)-y/2,\ (k-1)(y-1)-x/2\right\}.
$$
W pierwszej gałęzi można dodać $\tfrac12\sum_{e\in C_1}(1-2d_e)_+$,
a w drugiej analogiczną sumę po drugim cyklu. Wystarczy zachować
część dodatnią z (1). H55 wynika więc między innymi dla $l>1$
i $x\ge1+y/(2l-2)$.
Gdy $k=1$ i $x=0$, druga gałąź daje H55 przy dowolnym $y$.
Przy $k,l\ge2$ i $0\le x,y<1$ obie gałęzie przed poprawką
są ujemne.
