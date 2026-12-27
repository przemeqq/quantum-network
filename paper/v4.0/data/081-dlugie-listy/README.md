# 081 · Dwie dostatecznie długie listy

**Mocniejszy wynik.** [Krótszy dowód](bliski.md) zastępuje §§4–6,
obniża progi do $k\ge10$, $l\ge50$ po ewentualnej zamianie list
i ogranicza możliwe długości najmniejszego kontrprzykładu.

**Twierdzenie.** W dowolnej pseudometryce ptolemejskiej o średnicy
co najwyżej 1, dla list długości $m=2k+1$, $n=2l+1$, zachodzi
$$
F(A,B)=R-lX-kY+2kl-k-l\ge0
\qquad\text{gdy}\quad k\ge32,\ l\ge6500.
$$
Można zamienić listy miejscami. Nie ma warunków na sumy defektów.
Punkty mogą się powtarzać. W szczególności nie istnieje ciąg
kontrprzykładów, w którym obie długości dążą do nieskończoności.
Stałe służą uproszczeniu rachunku.

Używamy [073](../073-dwa-wiersze/README.md) oraz przypadku
dwóch trójkątów z [dodatku o wielokątach, „Dolna granica przed skracaniem”](../../pl/polygons.pdf).
Oznaczenia $X,Y,R,x=m-X,y=n-Y$ jak w [069](../069-dwa-cykle/README.md).

## 1. Koszt pary i nierówność dla jednej pozycji

Dla listy $A=(a_i)$ o bokach $r_i=d(a_i,a_{i+1})$ i pary $P,Q$
oznaczmy $d(P,Q)=1-\tau$, $f_i=d(a_i,P)$, $h_i=d(a_i,Q)$ oraz
$$
s_i=(f_i+h_i+f_{i+1}+h_{i+1})/2-r_i,\quad S=\sum_i s_i,
\quad g_A(P,Q)=S-1+2k\tau .
$$
Z trójkąta $s_i\ge0$. Na mocy 073
$$
0\le G=S-1+2\tau=g_A(P,Q)-2(k-1)\tau .
$$
Przy $L_i=s_{i-1}+s_i$, $c_i=1-|f_i-h_i|$ zachodzi
$$
c_i(S-2L_i)\le G. \tag{1}
$$
Dla $\tau\ge1/2$ wystarczy $G\ge S$. Inaczej mnożymy (3) z 073
przez $(1-\tau)^2$. Wyprowadzenie tamtej nierówności używa tylko
(2) i naprzemiennej sumy na ścieżce po usunięciu pozycji $i$,
więc zachodzi również bez założenia $S\le\alpha$ z tamtego dowodu.
Przy $b_i=f_i+h_i-1$ otrzymujemy
$(b_i+c_i)L_i\ge b_i^2+Sc_i-G$. Teraz $b_i\le c_i$.

Niech $\gamma_A$ będzie minimum $g_A(P,Q)$ po parach z sumy zbiorów
pozycji pierwotnych list. Używamy tego samego zbioru podczas skracania
list. W szczególności $\gamma_A$ nie zmienia się przy skracaniu $B$.

## 2. Rozkład na trójkąt i pary

Dla $k\ge32$ istnieje trójka kolejnych pozycji $T$ listy $A$ taka, że po
połączeniu pozostałych pozycji w kolejne rozłączne pary $M$ mamy
$$
E_A=X-X_T-2\sum_{uv\in M}d(u,v)\le12\gamma_A. \tag{2}
$$
Tutaj $X_T$ to obwód trójkąta, łącznie z bokiem domykającym.
Dla $\gamma_A\ge1/12$ wystarcza średnia po $m$ wyborach początku trójki.
Każdy bok listy występuje dwa razy w trójkach i $k-1$ razy w parach.
Średnia wynosi $(X-\sum_i d(a_i,a_{i+2}))/m\le1$.

Dalej niech $P,Q$ realizują $g=\gamma_A<1/12$.
Wtedy $\tau\le g/62$, $S=1+g-2k\tau\ge1-g/(k-1)$.
Numerujemy od pozycji $0$ z $L_0\le2S/m$ i zamieniamy punkty pary
tak, aby $f_0\ge h_0$. Z (1)
$$
c_0\le g/((1-4/m)S)\le 1.08g .
$$
Dla całkowitych $i$ niech $(u_i,v_i)=(f_i,h_i)$ przy parzystym $i$,
a przy nieparzystym $(u_i,v_i)=(h_i,f_i)$. Zatem
$(u_{i+m},v_{i+m})=(v_i,u_i)$. Piszemy
$$
e_i=v_i+u_{i+1}-r_i\ge0,\qquad w_i=e_i+\tau,\quad
W=\sum_{i=0}^{m-1}w_i=S-1+c_0+m\tau=g+c_0+\tau\le 2.1g.
$$
Ptolemeusz daje $(1-\tau)r_i\le u_i u_{i+1}+v_i v_{i+1}$, czyli
$$
(1-u_i)u_{i+1}+v_i(1-v_{i+1})\le w_i. \tag{3}
$$
Mamy $u_0\ge1-c_0>1/2$, $u_m=v_0\le c_0<1/2$. Niech $p$ będzie
pierwszym indeksem, dla którego $u_p\le1/2$. Wtedy $u_j\le1/2$
dla $p\le j\le m$, bo $u_{j+1}\le2w_j\le2W<1/2$.
Z (3) i $r_i\le1$ dostajemy
$$
\begin{aligned}
u_j&\le2w_{j-1} &&(p+1\le j\le m),\\
1-u_j&\le2w_j &&(0\le j\le p-2),\\
v_j&\le 1-u_{j+1}+e_j\le2w_{j+1}+w_j &&(0\le j\le p-3).
\end{aligned} \tag{4}
$$

Wybieramy $T=(a_{p-2},a_{p-1},a_p)$, $D'=d(a_{p-2},a_p)$.
Zbiór pozostałych indeksów w kolejności cyklicznej to
$N=[p+1,m+p-3]$ na osi całkowitej. Z trójkąta
$r_j\ge1-\tau-u_j-u_{j+1}$ dla każdej pary $j,j+1$ z $M$,
bo oba $u$ mierzą odległość do różnych końców $P,Q$ (jako pozycji).
Na pozostałych $k$ bokach poza trójką i parami używamy $r_j\le1$,
z wyjątkiem $r_p\le v_p+u_{p+1}$. Zatem
$$
E_A\le (v_p-D')+u_{p+1}+\sum_{j\in N}u_j+(k-1)\tau . \tag{5}
$$
Dla $p\ge2$ z Ptolemeusza i (3) mamy
$$
v_p-D'\le 1-u_{p-2}+v_{p-2}u_p
\le 3w_{p-2}+w_{p-1}.
$$
Istotnie $u_{p-2}v_p\le (1-\tau)D'+v_{p-2}u_p$
oraz $u_p\le1-v_{p-1}+e_{p-1}$.
Dla $p=1$ w tej samej granicy $u_{-1}=v_{m-1}$,
$v_{-1}=u_{m-1}$ oraz $1-v_{m-1}\le\tau+u_{m-1}$,
więc $v_p-D'\le4w_{m-2}+\tau$.

Po podstawieniu (4) do (5) każdy $w_j$ ma współczynnik najwyżej 5.

* Dla $2\le p<m$ indeksy z $N$ przed $m$ używają $2w_{j-1}$.
  Indeksy od $m$ używają $2w_{j-m+1}+w_{j-m}$.
  Pierwsza grupa zaczyna się od $w_p$, druga kończy na $w_{p-2}$
  ze współczynnikiem co najwyżej 2. Dodatkowe $u_{p+1}$ używa $2w_p$.
* Dla $p=m$ indeksy z $N$ dają tylko drugą grupę, od $j-m=1$.
  Dodatkowe $u_{p+1}$ używa $2w_2+w_1$. To inne wyrazy niż
  $w_{m-2},w_{m-1}$.
* Dla $p=1$ używamy pierwszej grupy od $w_1$ do $w_{m-3}$
  oraz dodatkowo $2w_1$.

Zatem $E_A\le5W+k\tau\le5.5 W\le12g$, co dowodzi (2).

## 3. Słabsza dolna granica przy obu długich listach

Dla $k,l\ge32$ zachodzi
$$
F(A,B)\ge-12l\gamma_A .\tag{6}
$$
Z definicji, dla każdego rozkładu jak w §2,
$$
F(A,B)=F(T,B)+\sum_{uv\in M}g_B(u,v)-l E_A.
$$
Rozkładamy też $B$ zgodnie z (2). W porównaniu $T$ i $B$ współczynnik
przy $E_B$ wynosi 1. Dla par z tej listy mamy $g_T\ge0$ z 073.
Dla dwóch trójkątów mamy $F\ge0$ z
[dodatku o wielokątach](../../pl/polygons.pdf). Wystarcza tam
trójkąt i Ptolemeusz, niezależnie od założeń o klikach i masach.
Gdy $R=0$, oba obwody wynoszą zero. Stąd $F(T,B)\ge-12\gamma_B$.
Suma po $M$ jest co najmniej $(k-1)\gamma_B$, więc dostajemy (6).

## 4. Koszt poza krótkim łukiem

Dla każdej pary $P,Q$ można pominąć co najwyżej osiem boków $A$
tak, aby suma $s_i$ na pozostałych bokach była co najwyżej $3G$.
Przy $S\le3G$ jest to natychmiastowe. Inaczej oznaczmy pozycje
z $L_i\le S/4$. Nieoznaczonych jest najwyżej siedem, bo
$\sum_i L_i=2S$. Na oznaczonych (1) daje $c_i\le2G/S<1$.

Między kolejnymi oznaczonymi pozycjami istnieje łuk, na którym
znaki $f_i-h_i$ na końcach nie zgadzają się z naprzemienną zmianą
znaku na każdym kroku. W przeciwnym razie po pełnym obrocie znak
zmieniłby się na przeciwny. Ten łuk ma najwyżej osiem boków.
Ponieważ $2s_i\ge|(f_i-h_i)+(f_{i+1}-h_{i+1})|$,
naprzemienne sumowanie daje na łuku sumę kosztów co najmniej
$1-2G/S$. Poza nim zostaje co najwyżej
$$
S-1+2G/S=2G+(S-1)(1-2G/S)\le3G.
$$

## 5. Odległość końców trójki

Dla dowolnych punktów $U,V,W$ oznaczmy $d(U,V)=1-\tau$,
$d(V,W)=1-\sigma$. Wówczas dla każdego boku $a_i,a_{i+1}$ mamy
$$
d(U,W)\le 2(s_i(U,V)+s_i(V,W))+\tau+\sigma .\tag{7}
$$
Niech $r=r_i$ oraz $s=s_i(U,V)+s_i(V,W)$.
Dla $r\le1/2$ wystarcza $s\ge2-\tau-\sigma-2r$ i $s\ge0$.
Dla $s\ge1/2$ teza też zachodzi. Dalej $r>1/2>s$.

Dla $Z=U,V,W$ zapiszmy jego dwie odległości do końców boku jako
$t_Z+b_Z,t_Z+r-b_Z$, w odwrotnej kolejności dla $V$.
Z trójkąta $t_Z\ge0$, $b_Z\in[0,r]$.
Mamy $s=t_U+2t_V+t_W$. Ptolemeusz daje, przy
$H(b,c)=b+c-2bc/r$,
$$
H(b_U,b_V)\le r-1+\tau+t_U+t_V+2t_U t_V/r.
$$
Analogicznie dla $W,V$ z $\sigma$.
Suma lewych stron jest co najmniej
$\min(b_U+b_W,2r-b_U-b_W)$, bo jest liniowa w $b_V$.
Z trójkąta przez jeden z końców boku wynika
$$
d(U,W)\le t_U+t_W+2r-2+\tau+\sigma+s+2t_V(t_U+t_W)/r
\le 2s+\tau+\sigma,
$$
gdyż $t_U+t_W\le s<r$. To dowodzi (7).

Pomijamy z §4 najwyżej 16 boków łącznie dla dwóch par.
Sumujemy (7) po dowolnych $m-16$ pozostałych bokach.
Ponieważ $m-16\le12(k-1)$ oraz $m-16\ge3k/2$ przy $k\ge32$,
$$
d(U,W)\le\frac4k\big(g_A(U,V)+g_A(V,W)\big). \tag{8}
$$

## 6. Usuwanie pary przy dużej długości

Przypuśćmy, że $F(A,B)<0$ i $l\ge261$. Niech
$d_j=d(b_j,b_{j+1})=1-\tau_j$,
$H_j=g_A(b_j,b_{j+1})/k$. Z 073
$$
\tau_j\le\frac{k}{2k-2}H_j\le0.52H_j,\qquad
k\sum_j H_j=2F+2k-2+x<2k .
$$
Rzeczywiście $x<2$. W przeciwnym razie (073, §6) wymaga
$y>2(l-1)$ i jednocześnie $x>2(k-1)(y-1)>m$.

Wybieramy cztery kolejne boki o sumie $H$ co najwyżej $8/n$.
Niech $j$ oznacza większy z dwóch środkowych kosztów, przy remisie
dowolny. Niech $H=H_j$ i $q=8/n$.
Oznaczmy $L=d(b_{j-1},b_{j+1})$, $M=d(b_j,b_{j+2})$.
Z (8) obie liczby są co najwyżej $4q$, a jedna co najwyżej $8H$.
Po usunięciu pozycji $j,j+1$ wstawiamy bok długości
$D'=d(b_{j-1},b_{j+2})$. Spadek obwodu wynosi $2d_j+e$,
gdzie $e=d_{j-1}+d_{j+1}-d_j-D'$.
Ptolemeusz daje
$$
d_j e\le LM-(\tau_j-\tau_{j-1})(\tau_j-\tau_{j+1})
\le (32+0.52^2)qH.
$$
W ostatnim kroku dodatni wkład drugiego wyrazu wymaga, aby
$\tau_j$ leżało między oboma sąsiadami. Wtedy jeden moduł jest
najwyżej $\tau_j$, a drugi co najwyżej $0.52q$.
Przy $n\ge523$ mamy $d_j\ge1-0.52q$ oraz
$2(32+0.52^2)q\le1-0.52q$. Stąd $e\le H/2$.
Dla skróconej listy $B'$ otrzymujemy
$$
F(A,B)-F(A,B')=g_A(b_j,b_{j+1})-k e\ge\gamma_A/2. \tag{9}
$$

## 7. Zakończenie

Gdyby dla $k\ge32$, $l\ge6500$ zachodziło $F<0$, każda redukcja
(9) zachowywałaby tę ostrą nierówność. Skracamy do $l'=260$.
Dla tej listy stosujemy (6), a następnie sumujemy (9), otrzymując
$$
F(A,B)\ge\big((l-260)/2-12\cdot260\big)\gamma_A\ge0.
$$
Sprzeczność kończy dowód.

[Sprawdzian](sprawdz.py) kontroluje stałe i wybrane przypadki
nierówności na liczbach całkowitych. Dowód nie wymaga tych testów.
