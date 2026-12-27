# 079 · Krótkie ścieżki przy dużej średnicy

**Twierdzenie.** Dla dowolnego rozkładu skończonego grafu prostego
na $t\ge1$ rozłącznych krawędziowo
pięciokątów, dowolnego [pakowania niezgodnych podrodzin](../046-pakowanie/README.md)
wagi $\nu$ oraz dowolnej dopuszczalnej pseudometryki o średnicy
$D\ge48/49$ zachodzi
$$
 \boxed{\sum_C Y_C\le 4t+\frac{(t-\nu)^2}{4(3t+\nu)}}.
$$
Suma obejmuje obwody wszystkich pięciokątów w tej pseudometryce.
Nie zakładamy żadnego ograniczenia na $t/\nu$. Przy $D<48/49$
potrzebny jest osobny dowód.

## 1. Sprowadzenie do 34 układów

Niech $s=\sqrt{1-D}\le1/7$. Stosujemy
[077, §2](../077-piec-srednica/redukcja.md) z
$a=\max(s,1/10)$, $L=1/(2a)$ oraz
$$
 p=d/D,\quad k=(1-D)/D,\quad
 M=(L+1)k+\frac{1+k}{4L},\qquad e_C=Y_C/D-4.
$$
Wystarczy rozpatrzyć przypadek $u=\max_C(Y_C-4)<115/1444$
po [064](../064-piec-styczna/README.md).
Dla każdej niezgodnej podrodziny rozmiaru $m\ge3$ wystarczy pokazać
$\sum e_C\le(m-1)M$. Dla par używamy osobnej granicy z 045,
jak w 077. Każdy cykl spełnia $e_C\le M$ z
[004, (1)](../004-rownosc/README.md). Jeżeli warunek dla $m$ zawodzi,
to dla każdej grupy $r$ cykli tej podrodziny
$$
 \sum_{i=1}^r e_{C_i}>(r-1)M.                                      \tag{1}
$$
W szczególności każdy $e_C>0$. Przy $s=0$ test trzypunktowy
z §3 daje $h_i=0$, a $e_C\le\sum_{i\in C}h_i=0$ kończy dowód.

Ustalmy końce średnicy $P,Q$. Kolorujemy pozycję według bliższego końca,
rozstrzygając remisy konsekwentnie. Z 077 każdy cykl ma jedyną
jednobarwną krawędź $cd$. Zapisujemy go jako $(c,j,y,j',d)$.
Graf krawędzi jednobarwnych zawiera nieparzystą obręcz albo nieparzystą
prostą ścieżkę, której oba końce występują na pozycjach wewnętrznych
$j,y,j'$ pięciokątów. W 077 wykluczyliśmy obręcze i ścieżki od długości 5.

Wybieramy pozostałą ścieżkę i po jednym świadku dla obu końców.
Przy dwóch wybranych cyklach dodajemy dowolny trzeci. Pozostałe
utożsamienia punktów nie są wymagane. W dowodzie pozycje mogą mieć
odległość zero. Masy na tym samym punkcie dodajemy. Po ewentualnej
zamianie etykiet $P,Q$ końce ścieżki mają barwę $P$.
Łączna liczba wybranych cykli $r$ wynosi od 3 do 5.

| Układ | Położenia świadków | Źródło listy | Liczba |
|---|---|---|---:|
| Jedna krawędź | wspólny lub dwaj zewnętrzni | [027, §1](../027-trzy-pieciokaty/README.md) | 8 |
| Trzy krawędzie | obaj na ścieżce | 027, bez trójkąta i jednej krawędzi | 3 |
| Trzy krawędzie | wspólny zewnętrzny | [034, §1](../034-sciezka-trzy/README.md) | 2 |
| Trzy krawędzie | jeden zewnętrzny | 034, środek lub przeciwległy koniec | 12 |
| Trzy krawędzie | dwaj różni zewnętrzni | 034 | 9 |

Z tych dwóch katalogów bierzemy tylko definicje układów i porządki na
$x_i$ opisane poniżej. Każdy układ badamy na czterech przedziałach
dla $\theta=L-7/2$, o kolejnych krańcach
$0,1/5,9/20,4/5,3/2$.

## 2. Jeden test mas dla całego przedziału

Niech $L\in[A,B]$ będzie jednym z tych przedziałów po przesunięciu
o $7/2$. Przyjmijmy $H=1/(2A-1)\le1/6$ i $U=(1+H)/2$.
Dla pozycji $i$ niech $P_i$ będzie bliższym końcem średnicy, a $Q_i$
drugim. Używamy zmiennych
$$
 \ell_i=p_{iP_i},\quad t_i=1-p_{iQ_i},\quad
 h_i=\ell_i-t_i,\quad x_i=\ell_i+t_i,\quad z_i=\theta h_i,\quad V=\theta M .
$$
Z trójkąta i wyboru barwy mamy $0\le t_i\le\ell_i$ oraz $x_i\le1$.
Z testu na masach $L,L,1$ w $P,Q,i$ dostajemy $h_i\le M$.
Przy $L<5$ mamy $s=1/(2L)$, $M=1/(2L-1)$, $V=1/2-3M$.
Przy $L=5$ mamy $1/20\le M\le1/9$ i $V=3M/2\le1/2-3M$.
Zatem $M\le H$, $\ell_i\le U$. Para $(M,V)$ leży na odcinku
z końcami
$$
 \left(\frac1{2T-1},\frac{T-7/2}{2T-1}\right),\quad T=A,B,
$$
lub, gdy $B=5$, także na odcinku od drugiego końca do $(1/20,3/40)$.

W sprawdzianie używamy osobnych współrzędnych $z_i,V$.
Ograniczamy $\theta$ przez $A-7/2,B-7/2$ lub szerzej przez $0,3/2$
w iloczynach z $h_i$, $M-h_i$ oraz $M$. Ponadto
$|z_i-z_j|\le 2(B-7/2)p_{ij}$ z dwóch nierówności trójkąta.
Te ograniczenia zapisują kody `b1`–`b6`, `zh,zl,vh,vl,Vh,Vl,ll`.

**Test przesunięty.** Dla dowolnych mas $w_i\ge0$ o sumie 8
na wszystkich pozycjach wraz z $P,Q$ mamy
$$
 \sum_{i<j} w_i w_j p_{ij}+\sum_i w_i z_i
 \le \frac{63}4+\frac72 M+V .                                    \tag{2}
$$
Istotnie dodajmy po $\theta$ do $P,Q$. Lewa strona testu mas
w skali $p$ zwiększa się o $\theta^2+8\theta+\sum_i w_i z_i$.
Górna granica to $(L+1/2)^2(1+k)=L^2+L+LM$.
Po odjęciu $\theta^2+8\theta$ dostajemy (2).
Jest to nierówność liniowa we wszystkich niewiadomych, a współczynniki
nie zależą od $L$. Kod `m` normalizuje podany wektor do sumy 8.

**Drugi test.** Dla mas sumy 1 w skali $p$ mamy
$4\sum_{i<j}w_iw_jp_{ij}\le1+k$. Kod `aM` używa
$k\le(M-c)/b$. Dla $B<5$ bierzemy
$$
 b=1+\frac{4AB+1}{2(A+B)},\qquad c=\frac1{2(A+B)}.
$$
To sieczna wykresu wypukłej funkcji $k=M^2/(1+2M)$
na końcach zakresu $M$. Dla $B=5$ bierzemy
$$
 c=1/20,\qquad b=(2A+1)(1-(2A-1)/20).
$$
Tu wykres składa się z odcinka $k=(M-1/20)/(121/20)$
na $[1/20,1/9]$ oraz tej samej krzywej na $[1/9,H]$.
W punkcie złączenia obie pochodne wynoszą $20/121$.
Funkcja pozostaje wypukła, więc znów wystarcza sieczna.

## 3. Nierówności dla pięciokąta

Oprócz trójkąta (`t`), średnicy i przedziałów zmiennych
(`min,max,c,h`) oraz porządku z 027 i 034 (`r,s`) używamy
[004, §1](../004-rownosc/README.md). Dla $J_C=\sum_{i\in C}h_i$
i $g_C=J_C-e_C$ mamy
$$
 g_C\ge0,\quad\sum_{\{i,j\}\subset C}p_{ij}\ge 2e_C+6,\quad
 2e_C+(L-2)J_C\le LM.
$$
Są to kody `e,w,j`. Ostatnia nierówność ma postać
$e_C+(1-2/L)g_C\le M$. Stąd dla $L\ge7/2$
$$
 2e_C+\tfrac32 J_C\le\tfrac72 M,\qquad
 \sum_C g_C\le\tfrac73\sum_C(M-e_C)<\tfrac73 M\le\tfrac7{18}.
$$
Używamy odpowiednio `a,G` oraz $e_C\ge0$ (`nE`), dzięki (1).

Dla trzech pozycji $P,Q,i$ zachodzi
$h_i^2\le4s^2\ell_i(1-t_i)$ jak w [005, (6)](../005-nieparzyste/README.md).
Stąd $7h_i\le \ell_i/r+r(1-t_i)$ dla każdego $r>0$ (`C`).
Na środkowej pozycji $y$ cyklu mamy $x_y\le7M/3$ (`y`).
Istotnie [040, (2) i jego dowód](../040-sciezka-wewnetrzna/README.md)
dają
$$
 g_C\ge h_y+2\min(1,(1-U)/\ell_y)t_y,
$$
z mnożnikiem 1 dla $\ell_y=0$. Gdyby $\ell_y>1-U\ge5/12$,
prawa strona wynosiłaby co najmniej $2(1-U)-h_y\ge2/3$.
Zatem $x_y=h_y+2t_y\le g_C$.

## 4. Wiersze dla par i czwórek

Na gałęzi drzewa przyjmujemy $a\le x_i\le b$ (`b`, siatka $10^{-4}$).
Podział jest ciągły. Dzieci odpowiadają nierównościom $\le$ i $\ge$
w punkcie podziału, więc siatka nie ogranicza dopuszczalnych odległości.
Używamy
$$
 \frac a2\le\ell_i\le L_i=\min(b,(b+H)/2),\qquad
 1-\frac b2\le 1-t_i\le W_i=\min(1,1-(a-H)/2).
$$
Rozwinięcie Ptolemeusza dla $i,j,P,Q$ daje
$$
\begin{array}{ll}
 p_{ij}\le\ell_i+\ell_j-x_it_j-t_i h_j & (P_i=P_j),\\
 p_{ij}\le 1-t_i-(1-x_i)t_j+\ell_i h_j & (P_i\ne P_j).
\end{array}
$$
Kody `l3,a3` podstawiają odpowiednio dolne granice na $x_i,t_i$
i górne na $x_i,\ell_i$. W drugim wierszu nadwyżka nad $1-t_i$
jest co najwyżej $\min(Uh_j,H\ell_i)$ (`o3,p3`).
Jeżeli $x_i\le1/2$, to $1-x_i\ge\ell_i$ i nadwyżka jest co najwyżej
$\ell_i(h_j-t_j)\le4\ell_i/49$. Rzeczywiście,
$h_j-t_j=2h_j-\ell_j\le4s\sqrt{\ell_j}-\ell_j\le4s^2$.
Dotyczy to $i=y$ oraz wszystkich odpowiednich gałęzi (`px,px1`).

Z innego ustawienia tych samych czterech punktów otrzymujemy (`rv1`)
$$
 p_{iP_j}-p_{ij}\le p_{iP_j}t_j+p_{iQ_j}\ell_j.
$$
Współczynniki z prawej zastępujemy przez $L_i,W_i$ w kolejności
zgodnej z barwą. Przy przeciwnych barwach tę samą prawą stronę
można zapisać jako $(1+h_i)t_j+\ell_i h_j$ i użyć
$h_i\le\min(b,H)$ (`rv2`).

Pozostają dwa wiersze z dodatkowymi czwórkami.

* Dla pozycji $j$ i dwóch punktów $c,f$ oznaczmy $O=P_j$.
  Ptolemeusz daje
  $|p_{Oc}p_{jf}-p_{Of}p_{jc}|\le\ell_jp_{cf}$.
  Ponieważ $|p_{jc}-p_{Oc}|\le\ell_j$ i
  $|p_{Of}-p_{Oc}|\le p_{cf}$, otrzymujemy po dodaniu iloczynu
  tych różnic i zamianie $c,f$
  $$
  \max(p_{Oc},p_{Of})
     |p_{jf}-p_{Of}-p_{jc}+p_{Oc}|\le 2\ell_jp_{cf}.
  $$
  W kodzie `pp` dzielimy przez dodatnią dolną granicę maksimum
  i używamy $\ell_j\le L_j$.
* Niech $P_i=P_j$ i niech $c$ będzie dowolnym punktem. Ptolemeusz
  dla $c,i,j,Q_i$ daje
  $$
   p_{ci}-p_{cj}\le p_{cQ_i}p_{ij}+p_{ci}t_j-p_{cj}t_i.
  $$
  W kodzie `pp2` używamy górnej granicy na $p_{cQ_i}$ oraz
  $p_{ci}\le\min(1,p_{cP_i}+L_i)$ i $p_{cj}\ge\max(0,p_{cP_i}-L_j)$.
  Przedział zawierający $p_{cP_i}$ wyznaczamy z barwy i zakresu $x_c$.

## 5. Kontrola certyfikatu

W każdym liściu od $10^{14}(\sum_C e_C-(r-1)M)$ odejmujemy
kombinację wierszy zapisanych jako formy niedodatnie. Współczynniki
są nieujemnymi liczbami całkowitymi. Wystarczy wykazać, że pozostała
forma $R$ jest niedodatnia. Najpierw zastępujemy każdą zmienną
z dodatnim współczynnikiem przez 1, z wyjątkiem $M\le H$.
Przy ujemnym współczynniku wstawiamy 0. Stałą zachowujemy.
W szczególności $0\le z_i\le V\le(3/2)H\le1/4$.

W drugim teście korzystamy z niepustej listy pozycji wyróżnionych
$S$ określonej przez układ z 027 lub 034. Dla pierwszej pozycji
$c$ tej listy zdefiniujmy
$$
 F=\sum_{i\notin S}\ell_i+\sum_{i\in S}(M-h_i)+\sum_{i\in S}p_{ic}\ge0 .
$$
Sprawdzamy $R'=R+10^{10}F$. Każdy punkt poza $S$ przenosimy do $P_i$,
a punkty $S$ do $c$. Po tej operacji każda odległość zmieniła się
o co najwyżej $2F$. Teraz zastępujemy obie odległości od $c$ do końców
średnicy liczbami $(1+M\pm d)/2$, w kolejności $P,Q$.
Jeżeli wszystkie pozycje $S$ mają tę samą barwę, bierzemy
$d=p_{cP}-p_{cQ}$ przycięte do przedziału $[-(1-M),1-M]$.
Zmiana różnicy jest najwyżej $M-h_c$, bo wcześniej jej moduł
był co najwyżej $1-h_c$. Jeżeli barwy są różne, przyjmujemy $d=0$.
Wtedy pierwotna różnica miała moduł co najwyżej $2p_{ci}$ dla dowolnej
pozycji $i\in S$ o barwie przeciwnej do $c$. W obu przypadkach
każda odległość po obu operacjach zmienia się o co najwyżej $5F$.

Przyjmujemy $z_i=0$ poza $S$ i $z_i=V$ na $S$. Zmiana
jest najwyżej $3F/2$. Wartości $M,V$ pozostają bez zmian.
Sprawdzian potwierdza, że suma modułów współczynników $R'$ przy
odległościach i $z_i$, pomnożona przez 5, wynosi co najwyżej $10^{10}$.
Wystarczy zatem $R'\le0$ po podstawieniach. To forma afiniczna
w $M,V,d$. Badamy końce odcinków z §2 przy $d=0$ i ewentualnie przy
$d=\pm(1-M)$ ze znakiem zgodnym z barwą. Tak uzyskujemy
$R'\le 10^{10}F$ przed podstawieniami, czyli $R\le0$.

Oba testy wykluczają (1) w odpowiednich liściach. Zatem wszystkie
34 układy są wykluczone, co kończy dowód.

## 6. Odtworzenie

Potrzebny jest Python od wersji 3.10 z biblioteką standardową.
Z katalogu głównego projektu wykonaj

    python -B -X utf8 paper/v4.0/data/079-piec-krotkie/sprawdz.py

[Sprawdzian](sprawdz.py) czyta [certyfikat](certyfikat.json.gz)
i wykonuje obliczenia na ułamkach. Do wyszukania nieujemnych
współczynników służyły programy liniowe. Ich wyniki zmiennoprzecinkowe
nie stanowią podstawy rozstrzygnięcia.
