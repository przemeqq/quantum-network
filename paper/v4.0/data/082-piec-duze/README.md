# 082 · Pięciokąty przy $s\ge1/7$

**Twierdzenie.** Niech $D=1-s^2$ będzie średnicą dopuszczalnej tabeli,
$s\ge1/7$ i $u=\max_C(Y_C-4)\le115/1444$. Dla każdej niezgodnej
podrodziny $B$ o $3\le m=|B|\le8$ zachodzi
$$
 \boxed{Z_B=\sum_{C\in B}(Y_C-4)\le(4m-8)/49.}
$$
To wszystkie sześć celów (3) z [redukcji](../077-piec-srednica/redukcja.md).
W dowodzie używamy [sprawdzianu](sprawdz_duze.py) oraz
[danych](duze.json.gz). Potrzebny jest Python 3.10 lub nowszy
z biblioteką standardową. Uruchom w katalogu tej pracy

    python -B -X utf8 sprawdz_duze.py

W §6 korzystamy też z osobnego certyfikatu 040. Z katalogu głównego
projektu wykonaj

    python -B -X utf8 paper/v4.0/data/040-sciezka-wewnetrzna/sprawdz.py

## 1. Dwie postacie celu

Załóżmy przekroczenie granicy. Przechodzi ono na dowolny podzbiór
$r$ cykli po zastąpieniu $m$ przez $r$, ponieważ $u<4/49$.
Z [redukcji, §2](../077-piec-srednica/redukcja.md) każdy cykl w $B$ ma dokładnie jedną
krawędź jednobarwną. Stosujemy oznaczenia z [031](../031-blokady/README.md)
dla końców średnicy $P,Q$, odległości $p=d/D$ i wielkości
$\ell_i,t_i,h_i,x_i$. Wprowadzamy
$$
 K=1/D-1,\quad e_C=Y_C/D-4,\quad
 M_z=(z+1)K+(1+K)/(4z),\quad M=M_{7/2},\quad
 V=4/49,\quad W=4K+V(1+K).
$$
Mamy $K\ge1/48$ oraz
$$
 \alpha=M-W=(48K-1)/98\ge0,\qquad
 T_r=rW-2V(1+K)=(r-1)M+(9-r)\alpha.
$$
Dla każdego wybranego zbioru $r$ cykli zachodzi
$$
 \sum_C e_C>T_r.                                                   \tag{1}
$$
Użyjemy obu postaci $T_r$. W szczególności opłata $M$ za każdy
z maksymalnie $9-r$ dodatkowych cykli wymaga uwzględnienia różnicy
$\alpha$ w porównaniu z $W$.

Z [045](../045-wzor/README.md) w grafie krawędzi jednobarwnych jest
nieparzysta obręcz albo nieparzysta prosta ścieżka między dwoma
zablokowanymi końcami. W przeciwnym razie w każdej składowej można
wybrać do S stronę dwudzielności bez blokad. Wybieramy po jednym
świadku blokady na pozycjach $j,y,j'$ cyklu $(c,j,y,j',d)$.
Oprócz wymaganych utożsamień punkty można traktować oddzielnie
jak w [027](../027-trzy-pieciokaty/README.md). Odległość różnych
wystąpień może być zerowa, a ich masy sumujemy w teście.

## 2. Wspólne ograniczenia

Piszemy $e_* = \max_{C\in B} e_C$ oraz
$\varepsilon=W-e_*$, $\delta=M-e_*=\alpha+\varepsilon$.
Jeżeli $m\ge N$, z przekroczenia granicy dla $B$ wynika
$$
\begin{aligned}
 &(V-115/1444)(1+K)\le\varepsilon,\qquad
 N\varepsilon\le2V(1+K),\\
 &4K-V(1+K)+(N-1)\varepsilon\le e_C\le W-\varepsilon
 \qquad(C\in B).
\end{aligned}                                                       \tag{2}
$$
Istotnie, po odjęciu od $mW$ suma strat $W-e_C$ jest mniejsza
niż $2V(1+K)$, a każda strata wynosi co najmniej $\varepsilon$.
W grupach z §6 sprawdzian używa zmiennej DELTA równej $\delta$,
w pozostałych modelach liniowych równej $\varepsilon$.
W obu przypadkach mieści się ona w $[0,2]$.

Z [019](../019-piec/README.md) i ze średniej po $B$ mamy
$q=s^2<1/8-(N-2)V/N$. Z [005](../005-nieparzyste/README.md)
mamy $h_i\le s/(1-s)$. Wystarczy $K_{\max}(1+2H)\le H^2$,
aby uzyskać $h_i\le H$ przy $K\le K_{\max}$. Używamy tabeli.

| Zakres | $N$ | $K_{\min}$ | $K_{\max}$ | $H$ |
|---|---:|---:|---:|---:|
| pełny | 3 | $1/48$ | $115/1061$ | 0.455 |
| sm | 3 | $1/48$ | $1/35$ | 0.200 |
| lg | 3 | $1/35$ | $115/1061$ | 0.455 |
| cost, ext | 6 | $1/48$ | $3/37$ | 0.378 |
| g5 | 5 | $16/425$ | $33/400$ | 0.382 |
| g7 | 7 | $16/425$ | $143/2000$ | 0.350 |
| g8 | 8 | $1/48$ | $341/5000$ | 0.339 |

W każdym wierszu $N\ge5$ stosujemy $e_*\le M_z$ dla $z\ge2$
z [004](../004-rownosc/README.md) oraz
$$
 M_z-e_*\ge b\left(h_i-\frac{1+b}{z}\ell_i\right),
 \qquad z>2,\quad 0<b\le c(z-2).                              \tag{3}
$$
Przy $N\ge6$ mamy $c=1/2$ z [036, dodatek](../036-dlugie-greedy/dziewiec.md).
Wystarczają tam $K<3/37$, $e_*>4K+(1+K)/20$ i jedna krawędź
jednobarwna na najlepszym cyklu. Druga nierówność wynika ze średniej,
bo $2V/3>1/20$.
Przy $N=5$ bierzemy $c=2/5$ z [030, §4](../030-male-t/README.md).
W §1 tamtego dowodu wystarczają $H\le0.401$, $U=(1+H)/2\le0.701$
oraz $g_*<0.251$, gdzie $g_*=\sum_{i\in C_*}h_i-e_*$.
Z 004 dla $z=3$ dostajemy
$g_*\le3(M_3-e_*)<3(1+K)(1/12-12/245)<0.112$.
Daje to również obie granice $\ell_j+\ell_{j'}<0.84$ i
$\min(\ell_c,\ell_d)<0.608$ używane w 030.

## 3. Obręcze

Trójkąt uwzględniamy w §4. Dla obręczy $r=2k+1=5,7$
stosujemy [035, §§1–5](../035-obrecz-pelna/README.md) z $L=7/2$.
Wielkość $k$ w tym paragrafie jest połową $r-1$.
Dowód od nierówności (1) w 035 potrzebuje wyłącznie granic na
$\sum e_C/k$ i $\sum g_C/k$, gdzie $g_C=\sum_{i\in C}h_i-e_C$.
Na przedziale $s\in[a,b]$ oznaczamy
$$
 A(s)=\frac{4rs^2+(4r-8)/49}{k(1-s^2)}=T_r/k.
$$
Z (1) i 004 dla wybranego $z>2$ mamy
$$
 \frac1k\sum e_C>2M+O,\quad
 \frac1k\sum g_C\le G,\qquad
 O=\min_{s=a,b}(A(s)-2M),\quad
 G=\frac z{z-2}\max_{s=a,b}(rM_z/k-A(s)).
$$
Oba ekstrema występują na końcach, bo funkcje są afiniczne w $K$.
Mamy $O\ge0$ z §1. Nie używamy ograniczenia $O$ przez wkład
pominiętych cykli z 035. Służyło ono tylko uzyskaniu pierwszej
granicy, którą tutaj daje bezpośrednio (1).

Funkcja `obrecz` sprawdza rachunek z §6 w 035 dla tych granic.
Przedziały pokrywają zakres od $1/7$ do wartości, której kwadrat
jest co najmniej $1/8-(r-2)V/r$. Końce są w tysięcznych,
$z$ w setnych. Węzły 0 i 1 dzielą na połowy odpowiednio zakres $R$
i $v$, znak x odrzuca puste pole. Stałe $B,c,P_0$ są w skali $10^8$.
Test lokalny z 035 zwiększa skalę rachunku do $10^{15}$.
Dla wszystkich 636 pól zachodzi warunek wystarczający z 035, §4.
Otrzymujemy sprzeczność z (1).

## 4. Trójkąt oraz ścieżki długości 1 i 3

Bierzemy wszystkie 12 przypadków z 027, §1 oraz wiersze
joint, middle, far i outer z [034, §1](../034-sciezka-trzy/README.md).
Jeśli układ zajmuje dwa cykle, dobieramy dowolny trzeci z $B$.
W każdym układzie o $r=3,4,5$ cyklach sprawdzian wykazuje
$\sum e_C\le T_r$. Dla trójkąta, przypadku three oraz wszystkich
23 dodatkowych układów z 034 wystarcza pełny zakres tabeli.
Dla pozostałych dziesięciu trójek używamy obu przedziałów sm i lg.
W każdym przypadku wynik przeczy (1).

## 5. Ścieżka długości 5 ze świadkiem zewnętrznym

Mamy $m\ge6$. Używamy dodatkowej opłaty $Z(i)=t_i/2+6h_i/25$.
Na zewnętrznym cyklu $C$ dla jednego wybranego świadka $i$
sprawdzamy $e_C+t_i/2+h_i/4\le M$, a dla dwóch
$e_C+Z(i)+Z(i')\le M$. Pierwszy wynik daje także $e_C+Z(i)\le M$.
W trybie cost bierzemy oba porządki na $c,d$ przy $i=j$ i jeden
przy $i=y$ jak w [037](../037-oplaty/README.md).
Przy dwóch świadkach tej samej barwy pozycje to $j,j'$,
a symetria pozwala przyjąć $x_c\ge x_d$.

Niech $E$ oznacza zbiór końców z wybraną blokadą zewnętrzną,
$b$ liczbę różnych dodatkowych cykli. W trybie ext sprawdzamy
po samych pięciu cyklach ścieżki
$$
 \sum_{\rm ścieżka}e_C-\sum_{i\in E}Z(i)\le T_5-|E|\alpha .
$$
Z [041, §3](../041-piec-krawedzi/README.md) bierzemy 16 przypadków
iE i 3 przypadki EE. Wspólnego świadka także obejmuje EE,
bo używamy tylko obu opłat, a porządek w cyklu zewnętrznym
został już rozliczony w trybie cost. Po dodaniu $b$ granic dla
świadków dostajemy co najwyżej
$T_5-|E|\alpha+bM\le T_5+bW=T_{5+b}$, sprzecznie z (1).

## 6. Pozostałe długie ścieżki

**Obie blokady wewnętrzne do $s=4/21$.** Dla $r=5,7$ działa
[040](../040-sciezka-wewnetrzna/README.md) z pomocniczym $t=9$.
Sprawdzamy, dlaczego jego dane wystarczają bez dziewięciu cykli.
Przy $1/7\le s\le4/21$ zachodzi
$$
 s-3s^2-4/49=3(s-1/7)(4/21-s)\ge0.
$$
Zatem $\min_{z\ge2}M_z=(s+s^2)/D\ge W$ i
$\alpha\ge M-\min_{z\ge2}M_z$. Przez (1) mamy
$$
 \sum_{\rm ścieżka}e_C>(r-1)M+(9-r)(M-\min_{z\ge2}M_z).
$$
To dokładnie dolna granica potrzebna do wyboru $O$ i $G$ w 040,
§§1 i 6 dla $t=9$. Na każdym przedziale sprawdzianu 040
$O$ ogranicza od dołu ostatni składnik po podzieleniu przez
$(r-1)/2$, a $G$ wynika z tej dolnej granicy i 004. Cały dalszy
rachunek 040 dotyczy tylko ścieżki. Zakres $0.01\le s\le0.28$
i wszystkie założenia o kolorowaniu są zachowane.

**Podział na grupy.** W innych przypadkach korzystamy z
[039, §§1–2](../039-podzial/README.md). Numerujemy cykle ścieżki
od 0 do $r-1$, w kolejności $B_0,A_1,B_1,\ldots,A_k,B_k$,
gdzie $r=2k+1$. Grupa przy $A_i$ dostaje cały $e_{A_i}$,
a z sąsiednich $B$ całe $e_B$ dla skrajnego $B$ lub część
$\phi(v,j,y)=p_{vj}+p_{jy}+\ell_v-2$ przy wspólnym końcu $v$
dla rozdzielonego $B$. Dwie części pokrywają $e_B$ z trójkąta.
Od grupy skrajnej odejmujemy opłatę za jej zewnętrzny koniec,
a tę samą opłatę dodajemy w miejscu wybranego świadka. Na
rozdzielonym $B$ każda sąsiednia grupa dostaje połowę opłaty.
Nazwijmy wynik $H_i$. Standardowa opłata wynosi teraz
$Z(v)=7t_v/10+h_v/4$.

**Długość 7 z blokadą zewnętrzną.** Wtedy $m=8$.
W trybie g8 bierzemy wszystkie 18 przypadków oraz cele z tabeli
w 039, §2 ze stałymi $M=M_{7/2}$ i $\delta=M-e_*$.
Obowiązuje też druga opłata $Z'(v)=t_v+h_v/10$ w przypadkach jj i lr.
Ograniczenia na cykle i na $\delta$ pochodzą z (2) przy $N=8$
oraz (3). Dla siedmiu położeń z `check_groups(8)` saldo współczynników
przy $\delta$ jest nieujemne. Zatem po zsumowaniu wraz z jedynym
zewnętrznym świadkiem otrzymujemy najwyżej $7M\le T_8$.

**Długość 5 lub 7, obie blokady wewnętrzne, $s\ge4/21$.**
Wtedy $K\ge16/425$. Bierzemy odpowiednio g5 lub g7 z $N=r$.
Oba wybrane wystąpienia są na pozycji $y$ i należą do różnych cykli.
Nie używamy $Z'$. W grupie skrajnej l litery A, B, C oznaczają
kolejno świadka na $A_i$, całym skrajnym $B$ lub na połowie
rozdzielonego $B$. W grupie środkowej A oznacza $A_i$,
a B i C oznaczają lewą i prawą połowę. Nieobciążona grupa środkowa
ma kod plain. Oznaczamy przez $w$ liczbę świadków w grupie,
licząc połówki z wagą $1/2$.

W każdym przypadku sprawdzian potwierdza
$$
 H_i\le 2M+\big((9-r)w/2+c_i\big)\alpha.
$$
Korekty $c_i$ określa tabela.

| Grupa | $r=5$ | $r=7$ |
|---|---:|---:|
| l bez świadka | $1/2$ | $1/4$ |
| lAB | $-1/2$ | 0 |
| Pozostałe skrajne | 0 | 0 |
| Środkowa | nie występuje | $-1/2$ |

Dla skrajnej grupy są możliwe l, lA, lB, lC, lAB, lAC, lBC,
po dwa porządki na krawędzi jednobarwnej $A_i$.
Dla środkowej wystarczają plain, A, B, AB, BC, bo przez odwrócenie
można zamienić strony. W B i AB trzeba sprawdzić oba porządki,
a w pozostałych wystarcza jeden. Ewentualne zbieżności świadka
i końca grupy można rozdzielić zachowując odległość zero.

Dla pięciu cykli przy pustej skrajnej grupie obie blokady
muszą być na całych cyklach drugiej grupy, czyli w lAB.
Stąd $\sum c_i\le0$. Dla siedmiu cykli wystarcza
$2\cdot1/4-1/2=0$. Funkcja `internal` sprawdza to dla wszystkich
par różnych pozycji $1\le i\le r-1$, $0\le j\le r-2$.
Ponieważ suma $w$ to 2, po zsumowaniu dostajemy
$\sum e_C\le(r-1)M+(9-r)\alpha=T_r$, sprzecznie z (1).
To wyczerpuje wszystkie możliwości.

## 7. Kontrola certyfikatów liniowych

Wiersze m, t, d, n, c, r, w, e, g, b, H3, o3, p3, a3, l3, rv1, rv2
mają znaczenie z 027, 031 i 037, z bieżącymi $H,U$.
Kody k i lo ograniczają $K$, dn i du ograniczają DELTA.
Kody dl, tm, cmin i dd stosują (2) w kolejności zapisanych
tam czterech nierówności. Kod gamma oznacza $e_*\le M_z$, sup
oznacza (3). W obu $z$ podajemy w dwudziestych.
W sup ostatnia liczba $j$ daje $b=j/200$ w grupach g5, g7, g8
oraz $b=(z-2)j/10$ poza nimi.

W niektórych trójkach potrzebne są dwa dodatkowe wiersze.
W gałęzi $x_i\in[a,b]$ mamy
$$
 a/2\le\ell_i\le\min(b,(b+H)/2),\qquad
 1-b/2\le w_i=1-t_i\le\min(1,1+(H-a)/2).
$$
* **sp.** Jeśli $i,j$ mają tę samą barwę i bliższy koniec $P$,
  Ptolemeusz daje $p_{ci}w_j\le p_{cj}w_i+p_{cQ}p_{ij}$, więc
  $p_{ci}-p_{cj}\le p_{cQ}p_{ij}+p_{ci}t_j-p_{cj}t_i$.
  Po prawej bierzemy górne granice na $p_{cQ}$,
  $p_{ci}\le\min(1,p_{cP}+\ell_i)$ i dolną
  $p_{cj}\ge\max(0,p_{cP}-\ell_j)$.
* **cross.** Przy $P$ bliższym punktowi $i$ niech
  $X=p_{ic}+p_{Pb}-p_{ib}-p_{Pc}$,
  $Y=p_{ic}p_{Pb}-p_{ib}p_{Pc}$.
  Z Ptolemeusza $|Y|\le\ell_i p_{cb}$. Dla $v=p_{Pb}$ lub $p_{Pc}$
  różnica $vX-Y$ jest iloczynem różnicy $p_{Pb}-p_{Pc}$
  i odpowiednio $p_{Pb}-p_{ib}$ lub $p_{Pc}-p_{ic}$.
  Trójkąt daje $|vX-Y|\le\ell_i p_{cb}$, więc
  $\max(p_{Pb},p_{Pc})|X|\le 2\ell_i p_{cb}$.
  Bierzemy dolną granicę na maksimum i górną na $\ell_i$.
  Dzięki wartości bezwzględnej lewą stronę można oszacować od dołu
  przez iloczyn dolnej granicy i $X$ z jego znakiem.

Korzeń każdego drzewa odpowiada całemu zakresowi danego modelu.
Węzeł $[i,z,L,R]$ rozcina zakres $x_i$ przy $z/10000$.
W liściu od celu w skali $10^{17}$ odejmujemy wskazaną kombinację
wierszy $f\le0$ z nieujemnymi mnożnikami całkowitymi.
Resztę ograniczamy z góry przez przedziały z §2 i $0\le p_{ij}\le1$.
Sprawdzian potwierdza niedodatniość reszty we wszystkich 5156 liściach
121 drzew. Mnożniki znaleziono programowaniem liniowym w HiGHS.
Weryfikacja obejmuje wyłącznie liczby całkowite i wymierne.
