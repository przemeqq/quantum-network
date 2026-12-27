# 011 · H11 · Ostra poprawka od długości 17

## Twierdzenie

Niech $n\ge17$ będzie nieparzyste, $t\ge2$ i $x=n-2$. W klasie grafów
prostych z niezgodnym rozkładem na $t$ krawędziowo rozłącznych cykli $C_n$
mamy

$$
\boxed{\displaystyle \max_G\kappa_{\rm P}(G)=
T=t(n-1)+\frac{(t-1)^2}{4(tx+1)}.}
$$

To samo maksimum otrzymamy, jeśli wymagamy spójności. Definicję zgodności
i [konstrukcję osiągającą $T$](../005-nieparzyste/README.md) podano w 005.
Poniższy dowód górnej granicy zastępuje części 3–5 tamtego dowodu.
Nie ma ograniczenia liczby pozycji metrycznych.

## 1. Jeden konflikt

Załóżmy, że pewna dopuszczalna tabela daje sumę obwodów większą od $T$.
Stosujemy [nierówności (1) i (2)](../004-rownosc/README.md) oraz
[zaokrąglenie z 005, §1](../005-nieparzyste/README.md). Oznaczenia są wspólne
dla wszystkich cykli. Ustalamy końce średnicy $P,Q$, piszemy $D=d(P,Q)>0$,
$\bar d=d/D$, $s=\sqrt{1-D}$ oraz

$$
L=\frac{tx+1}{t-1},\qquad
M=\frac{(L+1)s^2+1/(4L)}{D},\qquad
e_C=\frac{Y_C}{D}-(n-1).
$$

Mamy $L\ge x\ge15$. Dla każdego cyklu (1) z $z=L$ daje $e_C\le M$.
Ponieważ $T/D=t(n-1)+(t-1)M$, mamy

$$
\sum_C(M-e_C)<M.
\tag{1}
$$

Każdy składnik sumy jest nieujemny. W szczególności każdy $e_C>0$.
Jak w 005 §3, z (1) z 004 dla $z=k=(x+1)/2$ i z założenia o średniej
otrzymujemy

$$
s^2<\frac{7x+3}{4(2x+1)(x^2-1)}<\frac{1}{x^2}.
$$

Deficyt pojedynczego cyklu względem $n-1+1/(4x)$ jest mniejszy niż
$(2x+1)/(4x^2)$, bo nie przekracza całkowitego deficytu. W oznaczeniach
z 005 dostajemy

$$
g<\frac{2x+1}{2x(x-1)},\quad
J\le\frac{(x+1)/x^2+1/(4x)+g}{D}<\frac16,\quad
\epsilon=\frac{g}{D(1-J)}<\frac1{10}.
$$

Wystarczy podstawić $x=15$ do malejących górnych ograniczeń.
Niech $P_i$ będzie bliższym z $P,Q$ dla punktu $i$. Remis rozstrzygamy
zawsze na rzecz $P$. To określa początkowe dwie barwy A i B. Oznaczamy

$$
l_i=\bar d(i,P_i),\quad h_i=\bar d(i,P)+\bar d(i,Q)-1,\qquad
q_i=h_i+4s^2 l_i .
$$

Z (5) i (6) w 005 wynika, że każdy cykl ma dokładnie jedną jednobarwną
krawędź. Poza jednym z jej końców wszystkie jego wierzchołki spełniają

$$
l_i\le\frac1{x-1}+\max(2\epsilon,\sqrt{\epsilon/2})<1/3.
\tag{2}
$$

W szczególności można wybrać ten wyjątek jako koniec o większym $l$.
W całym dowodzie $0\le h_i\le\min(l_i,1/14)$.

Utwórzmy graf $H$ z jednobarwnych krawędzi, po jednej z każdego cyklu.
Wierzchołek jest **zablokowany**, jeśli występuje w dowolnym cyklu poza
końcami jego jednobarwnej krawędzi. Porządkujemy wierzchołki malejąco
według $l_i$, a remisy dowolnie. Przechodzimy po tej liście. Wybieramy
wierzchołek do S, jeśli nie jest zablokowany i nie ma w $H$ wybranego sąsiada.

Gdyby każda krawędź $H$ miała wybrany koniec, miałaby dokładnie jeden.
W każdym cyklu uzyskalibyśmy zgodny wzór. Istnieje więc niepokryta
krawędź $ab$ pewnego cyklu $C_0$. Każdemu z $a,b$ przypisujemy jeden
**inny** cykl, który uniemożliwił jego wybór.

- Przy blokadzie wybieramy cykl, w którym punkt leży poza końcami
  jednobarwnej krawędzi.
- W przeciwnym razie wybieramy cykl odpowiadający krawędzi do wcześniej
  wybranego sąsiada.

W każdym tak wskazanym cyklu $C$ oznaczamy jednobarwną krawędź przez $cd$,
gdzie $c$ występuje wcześniej w ustalonym porządku. Zbiór $F$ przypisanych
do $C$ punktów jest podzbiorem $\{a,b\}$ i **nie zawiera $c$**. Wynika to
bezpośrednio z obu reguł. Tak więc każdy z $a,b$ ma $l\le1/3$ na mocy (2).
Wszystkie punkty $F$ mają tę samą barwę. Dwa wskazania mogą dotyczyć
tego samego cyklu.

## 2. Ile trzeba odzyskać na pozostałych cyklach

Dla punktów o tej samej barwie piszemy

$$
R_{ij}=l_i+l_j-\bar d(i,j),\qquad
0\le 2l_i l_j-l_i h_j-l_j h_i\le R_{ij}\le 2\min(l_i,l_j).
\tag{3}
$$

Dolne ograniczenie wynika z nierówności Ptolemeusza, górne z nierówności
trójkąta. Dla punktów o różnych barwach i $l_i\le1/3$ mamy

$$
1-\bar d(i,j)\ge l_i-q_i . \tag{4}
$$

To (7) z 005. Dowód wymaga tylko $1-l_i\ge2l_i$. Odejmując straty (4)
na dwóch krawędziach sąsiadujących z $ab$ w $C_0$, otrzymujemy

$$
e_{C_0}\le q_a+q_b-R_{ab}. \tag{5}
$$

**Cel lokalny.** Dla każdego z co najwyżej dwóch wskazanych cykli wystarczy
wykazać

$$
e_C+\sum_{i\in F}q_i\le M+\mathbf1_{|F|=2}R_{ab}.
\tag{6}
$$

Istotnie, po dodaniu (6) do (5) wyrazy $q_a,q_b$ znikają, a $R_{ab}$
można dodać najwyżej raz. Łączna strata na tych cyklach wraz z $C_0$
wynosi co najmniej $M$, wbrew (1).

Na ścieżce o co najmniej dwóch wierzchołkach każdemu wierzchołkowi
z dowolnego właściwego podzbioru możemy przypisać inną incydentną
krawędź. Wystarczy skierować wszystkie krawędzie ku jednemu z pominiętych
wierzchołków. Użyjemy tego, aby stosować (4) tylko raz na danej krawędzi.

## 3. Jednoczesna zmiana kilku mas

W teście masy liczymy energię $\sum_{i<j} w_i w_j\bar d(i,j)$.
Przy sumie mas $m$ jest ona co najwyżej $m^2/(4D)$.
Przeniesienie $r_i$ jednostek masy z $P_i$ do $i$ daje, poza częścią liniową,
składnik $-r_i^2 l_i$. Przy wielu przeniesieniach składniki mieszane wynoszą
$r_i r_j X_{ij}$, gdzie

$$
X_{ij}=\bar d(i,j)+\bar d(P_i,P_j)-\bar d(i,P_j)-\bar d(P_i,j).
$$

Dla jednakowych barw $X_{ij}=-R_{ij}$. Dla różnych barw nierówność
trójkąta daje

$$
X_{ij}\ge-\min(h_i,h_j)\ge-\min(l_i,l_j).
\tag{7}
$$

Na przykład $\bar d(i,j)\ge \bar d(i,P_j)-l_j$ daje $X_{ij}\ge-h_j$.
Wszystkie poniższe przeniesienia pozostawiają nieujemne masy. Suma
przenoszonych mas jest mniejsza niż 9, a na obu końcach średnicy
zaczynamy z masami co najmniej $14$. Masy w powtarzających się pozycjach
zawsze dodajemy.

## 4. Przypadek $u=l_c\le1/3$

Piszemy $v=l_d\le u$, $R=R_{cd}$, $I=F\setminus\{d\}$,
$b'=1+\mathbf1_{d\in F}$. Poniżej skracamy oznaczenie $b'$ do $j$,
więc $j\in\{1,2\}$. Po usunięciu krawędzi $cd$ pozostaje ścieżka.
Stosujemy (4) na różnych krawędziach przy $\{c,d\}\cup I$. Otrzymujemy

$$
e_C+\sum_{i\in F} q_i
\le h_c+jh_d-R+4s^2(u+jv)
+\sum_{i\in I}\bigl(2h_i-(1-8s^2)l_i\bigr). \tag{8}
$$

Niech $\gamma=1/2$ przy $j=1$ oraz $\gamma=79/100$ przy $j=2$.
Połóżmy

$$
K=L-1/3,\quad \tau=1/4,\quad Z=\frac K{K-\tau},\quad
A=Z(1+\gamma v),\quad B=Z(j+\gamma u).
$$

W tej części oznaczamy bliższy koniec średnicy dla $c,d$ przez $P$,
a drugi przez $Q$, zamieniając nazwy w razie potrzeby. Ustalone pozycje
$P_i$ pozostają bez zmian, także przy remisach.
Na $P,Q$ dajemy masy $K+\tau,K-\tau$. Przenosimy z $P$ do $c,d$
odpowiednio $A,B$, a do każdego $i\in I$ po 2 z jego bliższego końca.

Rozwinięcie z §3 daje

$$
\begin{aligned}
K\left[(1+\gamma v)h_c+(j+\gamma u)h_d+2\sum_{i\in I}h_i\right]
\le{}&K^2s^2/D+\tau^2+(A^2-2\tau A)u+(B^2-2\tau B)v\\
&+ABR+14\sum_{i\in I}l_i+K\mathbf1_{|F|=2}R_{ab}.
\end{aligned} \tag{9}
$$

Sprawdzamy współczynniki. Zmiana energii od pojedynczego przeniesienia
z $P$ wynosi $r_i[(K-\tau)h_i+2\tau l_i]-r_i^2l_i$.
Z $Q$ zmieniamy znak $\tau$. Ponieważ $K\ge44/3$, mamy $Z\le176/173$,
$A<1.3$, $B<2.31$. Gdy $j=1$, oba współczynniki są mniejsze niż $1.2$.

- Dla dwóch punktów $F$ składnik mieszany między nimi kosztuje najwyżej
  $K R_{ab}$, bo iloczyn przenoszonych mas jest mniejszy od $K$.
- Punkt $i\in I$ po stronie $Q$ kosztuje, poza tym składnikiem, najwyżej
  $(4+4\tau+2A+2B)l_i<14l_i$ z (7).
- Po stronie $P$ przy $j=1$ koszt wynosi najwyżej $(4+4A+4B)l_i<14l_i$
  z (3). Przy $j=2$ składnik z $d$ jest już uwzględniony w $K R_{ab}$,
  więc wystarcza $(4+4A)l_i$.

Stąd (9). Ponadto $14<K(1-8s^2)$ i $AB\le (1-\gamma)K$,
co wystarczy sprawdzić dla $K=44/3$, $u=v=1/3$ i obu $j$.
Z (3) mamy

$$
h_c+jh_d-R\le (1+\gamma v)h_c+(j+\gamma u)h_d-2\gamma uv-(1-\gamma)R.
$$

Łącząc (8) i (9), do wykazania (6) pozostaje

$$
(A^2-2\tau A)u+(B^2-2\tau B)v-2\gamma K uv+4Ks^2(u+jv)
\le \frac{K}{4LD}-\tau^2+\frac{4Ks^2}{3D}. \tag{10}
$$

### Kontrola (10)

Niech $K_0=44/3$, $Z_0=176/173$, $T_0=131/720$.
Ponieważ $D\le1$ i $K/L\ge44/45$, prawa strona (10) jest co najmniej
$T_0+4Ks^2/3$. Po rozwinięciu lewej strony użyjmy $1\le Z\le Z_0$
oraz $u+v\le2/3$. Otrzymujemy górne ograniczenie

$$
c_1u+c_jv-H(K)uv+4Ks^2(u+jv),
$$

gdzie

$$
c_i=i^2Z_0^2-2\tau i Z_0,\qquad
H(K)=2\gamma K-\left(2(1+j)\gamma+\tfrac23\gamma^2\right)Z_0^2+4\tau\gamma.
$$

To wyrażenie jest liniowe względem $v$ na $[0,u]$. Przy $v=0$
wystarcza $c_1/3<T_0$ oraz $4K s^2 u\le4K s^2/3$.
W obu przypadkach $H(K)\ge H(K_0)>12$. Przy $v=u$ przez dopełnienie
kwadratu wystarczy

$$
4H(K)(T_0+4Kz/3)-[c_1+c_j+4(1+j)Kz]^2\ge0,\quad z=s^2.
$$

Lewa strona jest wklęsła względem $z\in[0,1/225]$. Na jego końcach
jest wielomianem $a_0+a_1(K-K_0)+a_2(K-K_0)^2$. Poniżej podajemy
dolne ograniczenia współczynników, zaokrąglone w dół.

| $j$ | $z$ | $a_0$ | $a_1$ | $a_2$ |
|---:|---:|---:|---:|---:|
| 1 | 0 | 8.29 | 0.72 | 0 |
| 1 | $1/225$ | 11.42 | 1.26 | 0.022 |
| 2 | 0 | 0.24 | 1.14 | 0 |
| 2 | $1/225$ | 0.39 | 1.66 | 0.034 |

Wszystkie są nieujemne. To kończy pierwszy przypadek.

## 5. Przypadek $u=l_c>1/3$

Oznaczmy dwóch sąsiadów $c$ przez $N$. Mają różne barwy.
Piszemy $I=F\setminus N$, $J_0=N\cup F$, $f_i=\mathbf1_{i\in F}$.
Niech $\nu_i=\bar d(c,P_i)$, $\omega_i$ będzie odległością od $c$ do
drugiego końca średnicy, a $G_i=\bar d(c,i)-\nu_i$. Mamy

$$
1/3<\nu_i<3/4,\qquad -l_i\le G_i\le\nu_i h_i+(\omega_i-\nu_i)l_i.
$$

Pierwsze granice wynikają z $\nu_i+\omega_i=1+h_c\le1+1/14$.
Drugie to trójkąt i Ptolemeusz. Po usunięciu $c$ dostajemy ścieżkę.
Przypisujemy poszczególnym punktom $J_0$ różne krawędzie i stosujemy (4).
Ponieważ $\sum_{i\in N}\nu_i=1+h_c$, otrzymujemy

$$
e_C+\sum_{i\in F}q_i\le h_c+
\sum_{i\in J_0}\left[(1+f_i)h_i-
(1-4(1+f_i)s^2)l_i\right]+\sum_{i\in N}G_i .
\tag{11}
$$

Na $P,Q,c$ umieszczamy masy $L,L,1$. Dla $i\in N$ przenosimy
$r_i=1+f_i+\nu_i$ z $P_i$ do $i$. Dla $i\in I$ przenosimy $r_i=2$.
Test masy z §3 daje

$$
L(M-h_c)\ \ge\
\sum_{i\in J_0}(Lr_i h_i+r_i G_i-r_i^2l_i)
+\sum_{\{i,j\}\subseteq J_0}r_i r_j X_{ij}.
\tag{12}
$$

Po odjęciu $L$ razy odpowiednich części (11) zostają, oprócz składników
mieszanych, następujące dolne oszacowania.

- Dla $i\in N$ współczynnik przy $G_i$ wynosi $r_i-L<0$.
  Stosujemy górną granicę na $G_i$. Zostaje nieujemny składnik
  $r_i\nu_i h_i$ oraz co najmniej $(8.3-r_i^2)l_i$, ponieważ
  $\omega_i-\nu_i\le1/3+1/14$ oraz
  $15(1-8/225-1/3-1/14)>8.3$.
- Dla $i\in I$ używamy $G_i\ge-l_i$. Pozostaje co najmniej
  $[15(1-8/225)-4-2]l_i>8.4l_i$.

Rozliczmy składniki mieszane z (12). Jeśli $|F|=2$, para jego punktów
kosztuje najwyżej $L R_{ab}$ z (3), bo $r_i r_j<L$. To dokładnie dopuszczony
składnik w (6) po pomnożeniu przez $L$. Oznaczmy punkt z $N$ o barwie
wspólnej dla $F$ przez $p$, a drugi przez $q$.

1. Jeżeli $p\in F$, to $r_p<2.75$, $r_q<1.75$. Koszt pary $p,q$
   przypisujemy do $q$ przez (7). Jest dość miejsca, bo
   $1.75^2+2.75\cdot1.75<8.3$ i $2.75^2<8.3$.
   Ewentualny jeden punkt $i\in I$ ma już pokrytą parę z $p$ w $L R_{ab}$.
   Jego para z $q$ kosztuje najwyżej $3.5l_i$.
2. Jeżeli $p\notin F$, oba $r_p,r_q<1.75$. Koszt ich pary przypisujemy
   do $p$, bo $2\cdot1.75^2<8.3$. Dla $i\in I$ para z $p$ kosztuje
   najwyżej $7l_i$ z (3). Para z $q$ kosztuje najwyżej
   $3.5\min(l_i,l_q)\le1.4l_i+2.1l_q$. Razem przy $i$ wystarcza $8.4l_i$,
   a przy $q$ wystarcza $8.3l_q$, bo $1.75^2+2\cdot2.1<8.3$.

W obu przypadkach otrzymaliśmy (6). Sprzeczność z (1) kończy dowód.

[Sprawdzian stałych](sprawdz.py) korzysta wyłącznie z arytmetyki wymiernej.
Nie zastępuje dowodu wyboru świadków ani testów masy.
