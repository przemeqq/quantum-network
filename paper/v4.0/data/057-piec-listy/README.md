# 057 · Listy pięciokątów i całkowity iloraz liczby cykli przez wagę pakowania

Przyjmijmy [definicje z 048](../048-wiele-piec/README.md).
Dla pakowania niezgodnych podrodzin pięciokątów o dodatniej wadze $\nu$
piszemy $\tau=t/\nu\ge2$ oraz
$$
F(x)=\frac{(x-1)^2}{4(3x+1)}.
$$

**Twierdzenie.** Jeżeli $\tau$ jest liczbą całkowitą co najmniej 9, to
$$
\boxed{\kappa_{\rm P}\le4t+\nu F(\tau)
=4t+\frac{(t-\nu)^2}{4(3t+\nu)}.}
$$
Nie ograniczamy rozmiaru żadnej podrodziny. Wagi mogą być niecałkowite.
Dla wszystkich rzeczywistych $\tau\ge32$ wynik daje również 048.
Poniżej otrzymujemy dodatkowo oszacowanie błędu między liczbami całkowitymi
i kryterium dla mniejszych ilorazów.

## 1. Co wystarczy sprawdzić na liście

Dla ustalonej dopuszczalnej pseudometryki piszemy $Y_C$ na obwód cyklu
w skali $d$, $u=\max_C(Y_C-4)$ w całej rodzinie, a $C_*$ na cykl
osiągający maksimum. Niech
$$
b_C=4+u-Y_C\ge0.
$$
Pokażemy dla każdej niezgodnej podrodziny $B$ i każdej liczby
całkowitej $j\ge9$ nierówność
$$
\sum_{C\in B} b_C\ge ju-F(j). \tag{1}
$$
To jest [050, (11)](../050-wiele-piec/README.md) z pomocniczym
parametrem $j$ zamiast $\tau$. Po przemnożeniu przez wagi pakowania
i zsumowaniu dostajemy
$$
\sum_C Y_C\le 4t+\nu\big(F(j)+(\tau-j)u\big). \tag{2}
$$
Przy $j=\tau$ mamy tezę.

Przypuśćmy, że (1) jest fałszywa. Wybierzmy **dowolne** $r\le j$
różnych cykli z $B$ i dołączmy $j-r$ kopii $C_*$.
Dla takiej listy $\mathcal L$ mamy
$$
\sum_{C\in\mathcal L}Y_C
=j(4+u)-\sum_{C\ \text{wybrany}}b_C
>4j+F(j)=T(j). \tag{3}
$$
Każdą dopisaną kopię tworzymy na pięciu nowych wierzchołkach,
odwzorowanych kolejno na punkty $C_*$. Zachowujemy wszystkie pierwotne
identyfikacje wśród $r$ wybranych cykli. Taki graf jest prosty
i ma rozkład na $j$ rozłącznych krawędziowo pięciokątów, także gdy
$C_*$ był wśród wybranych. Odległości przenosimy przez odwzorowanie.
W teście mas dodajemy masy w przeciwobrazach tego samego punktu.
Trójkąt i Ptolemeusz są zachowane.

We wszystkich listach używamy tej samej pary średnicowej $P,Q$
całej początkowej tabeli. Zachowujemy te dwa punkty przy ograniczaniu
tabeli, w razie potrzeby jako wierzchołki izolowane. Dowody poniżej
używają $P,Q$ tylko do oceny odległości, wyboru barw oraz w testach mas.
Warunek (3) zapewnia $D=d(P,Q)>0$. Na remis zawsze wybieramy $P$.

Zastosujmy (3) najpierw dla $r=1$, osobno dla każdego cyklu z $B$.
Z [019](../019-piec/README.md) każdy z nich ma dokładnie jedną
krawędź jednobarwną. Ten wniosek nie wymaga niezgodności listy.
W szczególności otrzymujemy jedno ustalone kolorowanie dwoma barwami
na całej podrodzinie $B$.

## 2. Trzy cykle wystarczą do sprzeczności

Na $B$ stosujemy wybór z [036, §1](../036-dlugie-greedy/README.md).
Dla każdego cyklu zapisujemy $(c,i,y,i',d)$ z jednobarwną krawędzią $cd$.
Punkty $i,y,i'$ mają zakaz wyboru do S. Zakaz z dowolnego cyklu $B$
obowiązuje na całej podrodzinie. Porządkujemy punkty według nierosnących
$h_v=(d_{vP}+d_{vQ})/D-1$, remisy rozstrzygamy ustaloną kolejnością.
Wybieramy do S każdy dozwolony punkt bez wcześniej wybranego sąsiada
po krawędzi jednobarwnej.

Gdyby każda krawędź jednobarwna miała wybrany koniec, miałaby dokładnie
jeden. Po zmianie barwy tego końca na S każdy cykl zyskałby wymagany
wzór. Wobec niezgodności istnieje więc cykl $C_1$ z niepokrytą krawędzią
$12$. Każdemu z końców przypisujemy jeden cykl z $B$.

* Punkt z zakazem ma świadka w cyklu, w którym jest punktem wewnętrznym.
* Punkt dozwolony ma świadka w cyklu z jednobarwną krawędzią do wcześniej
  wybranego sąsiada. Wysokość tego sąsiada jest co najmniej tak duża
  jak wysokość rozpatrywanego punktu.

Żaden świadek nie jest $C_1$. Świadkowie mogą się pokrywać.
Bierzemy listę (3) złożoną z $C_1$, różnych cykli świadczących
i dopełnienia. Mamy $r=2$ albo $3$. W szczególności na liście
jest kopia globalnie najlepszego cyklu.

**Nie trzeba uruchamiać wyboru ponownie na liście.** Wystarczają
zachowane pozycje blokujące i nierówności wysokości. Sprawdzamy
dokładnie, które części wcześniejszych dowodów wykluczają te dane.
Nie zakładamy niezgodności wybranych dwóch lub trzech cykli.

Połóżmy $L=(3j+1)/(j-1)$,
$M=((L+1)(1-D)+1/(4L))/D$, $e_C=Y_C/D-4$,
$\delta=M-e_{C_*}$. Z (3) i [004, (1)](../004-rownosc/README.md)
mamy
$$
0\le\delta<M/j,\quad
\sum_{C\in\mathcal L}(M-e_C)<M,\quad
\sum_{C\ \text{wybrany}}e_C>(r-1)M+(j-r)\delta. \tag{4}
$$
Wszystkie stałe wyznaczane z przekroczenia $T(j)$ oraz testy przenoszenia
masy z najlepszego cyklu stosujemy do tej listy z parametrem $j$.

### Od 9 do 26

Jeżeli oba końce mają zakaz, układ wyklucza
[031, §§1–3](../031-blokady/README.md). Gdy zakazy pochodzą z jednego
cyklu, oba punkty zajmują w nim pozycje $i,i'$, gdyż są tej samej barwy.
Jako trzeci cykl bierzemy jedną kopię $C_*$. Dostajemy dokładnie
nierówność (1) z 031 także przy $r=2$, dodając $M-\delta$ po obu
stronach ostatniej nierówności (4).

Pozostaje przypadek, w którym po zmianie nazw punkt 1 ma wcześniej
wybranego sąsiada 0 na cyklu $C_0$. Mamy $h_0\ge h_1$.
Dla punktu 2 zostają cztery warianty.

| Wariant z 036 | Zachowane dane |
|---|---|
| DD | Cykl $C_2$ z wcześniejszym sąsiadem 3 o $h_3\ge h_2$. Można tak zamienić strony, by $h_1\ge h_2$. |
| DJ | Punkt 2 na pozycji $i$ albo $i'$ w $C_2$. |
| DY | Punkt 2 na pozycji $y$ w $C_2$. |
| DY1 | Punkt 2 na pozycji $y$ w $C_0$. |

W DD jedna krawędź do wcześniej wybranego sąsiada nie może świadczyć
dla obu końców. W DJ punkt 2 nie może być na $i,i'$ w $C_0$, gdyż
te punkty mają barwę przeciwną do 1. W DY1 używamy formalnie
$e_{C_2}=M-\delta$, czyli wartości na jednej z kopii $C_*$.
Inne zbieżności punktów są dozwolone. Także gdy $0=3$ w DD,
odległość dwóch wystąpień może wynosić zero.

Ostatnia nierówność (4) daje w każdym wierszu
$$
e_{C_0}+e_{C_1}+e_{C_2}-2M-(j-3)\delta>0.
$$
Jest to dokładnie nierówność (2) z 036. Wykluczają ją dla $j=9$
[043, dodatek](../043-wybor/dziewiec.md), dla $j=10,11$
[043](../043-wybor/README.md), a dla $12\le j\le26$
[036](../036-dlugie-greedy/README.md).
W §1 tych dowodów wybór zachłanny służy wyłącznie uzyskaniu podanych
pozycji i porządku wysokości. Dalsze testy na cyklach i zakresach
odległości nie używają decyzji wyboru na innych wierzchołkach.

### Od 27 wzwyż

Przyjmujemy porządek z $B$ także dla końców krawędzi jednobarwnej
każdego świadka. Oznaczamy wcześniejszy koniec przez $c$.
Jeżeli świadek odpowiada punktowi dozwolonemu, ten punkt jest $d$.
Punkt z zakazem leży na jednej z pozycji wewnętrznych.
Ponieważ oba punkty mają tę samą barwę, na jednym świadku tworzą
podzbiór $\{d,y\}$ albo $\{i,i'\}$. Dokładnie te przypadki
rozlicza §5 w [026](../026-lokalizacja/README.md) dla $27\le j\le47$
oraz §5 w [023](../023-koszty/README.md) dla $j\ge48$.

Przy $r=3$ górne granice na sumę trzech $e_C$ wynoszą odpowiednio
$2M+(2\cdot10.2+5.6\cdot0.637)\delta$ i $2M+(37+7.6)\delta$.
Przy $r=2$ dla dwóch $e_C$ wynoszą $M+25\delta$ i $M+46\delta$.
Są to co najwyżej prawe strony (4). Ponownie potrzebne są jedynie
pozycje i porządek wysokości na wskazanych cyklach. Daje to sprzeczność
w ostatnich zakresach i kończy dowód (1).

## 3. Mniejsze ilorazy i graf incydencji

Dla $2\le\tau\le3$ pełna H47 wynika z [046](../046-pakowanie/README.md).
Istotnie,
$$
\tau/12-F(\tau)=7/36-4/[9(3\tau+1)]\le3/20 .
$$
Dla całkowitego $3\le j\le8$ dowód (1) działa pod następującym
dodatkowym założeniem. Wystarczy, by $B$ zawierała niezgodną podrodzinę
$B'$ spełniającą opisany warunek. Można przyjąć $B'=B$.

W grafie incydencji jednej stronie odpowiadają pięciokąty z $B'$,
a drugiej wierzchołki występujące w co najmniej dwóch z nich.
Łączymy cykl z należącymi do niego wierzchołkami. Wymagamy, by każda
**prosta ścieżka** tego grafu zawierała co najwyżej $j$ węzłów
reprezentujących pięciokąty. W szczególności wystarczy $|B'|\le j$
lub co najwyżej $j-1$ wspólnych wierzchołków.

Przy $|B'|\le j$ po dopełnieniu kopiami lista nadal jest niezgodna,
więc (3) przeczy [045](../045-wzor/README.md).
W pozostałych przypadkach kolorujemy wszystkie cykle $B'$ jak w §1.
Jak w 045 graf ich krawędzi jednobarwnych zawiera nieparzysty cykl
albo prostą nieparzystą ścieżkę między dwoma punktami z zakazem S.
W przeciwnym razie w każdej składowej można wybrać jako S jedną stronę
dwudzielności bez zakazów.

* Nieparzysty cykl wyznacza ciąg różnych pięciokątów. Każde sąsiednie
  dwa w tym ciągu spotykają się w kolejnym punkcie cyklu.
  Po pominięciu ostatniego połączenia dostajemy prostą ścieżkę grafu
  incydencji przez wszystkie te pięciokąty.
* Na ścieżce między zakazami bierzemy pięciokąty jej krawędzi oraz
  po jednym świadku zakazu na każdym końcu. Same pięciokąty ścieżki
  łączymy w grafie incydencji przez jej różne punkty wewnętrzne.
  Świadka spoza tego ciągu dołączamy przez odpowiedni koniec ścieżki.
  Gdy ten sam zewnętrzny świadek blokuje oba końce, dołączamy go tylko
  z jednej strony. Świadków wewnętrznych już policzyliśmy.

W obu przypadkach wystarcza najwyżej $j$ różnych cykli. Dopełnienie
do $j$ daje listę spełniającą (3), a obręcz albo ścieżka z blokadami
pozostaje na liście. Przeczy to wykluczeniom z
[045, część o pięciokątach](../045-wzor/README.md).
Przy $j=3$ wszystkie konfiguracje są w [027](../027-trzy-pieciokaty/README.md).
Przy $4\le j\le8$ obręcz wyklucza [035](../035-obrecz-pelna/README.md),
a odpowiednie wiersze tabeli z 045 wykluczają ścieżki długości 1, 3, 5 i 7.
Te dowody wykluczają wskazany układ przy przekroczeniu progu, niezależnie
od istnienia innego zgodnego kolorowania listy.

W ten sposób (1) zachodzi dla $B'$ i przez nieujemność $b_C$ także dla $B$.
Jeżeli warunek spełnia każda podrodzina o dodatniej wadze, to (2)
i teza dla $\tau=j$ pozostają prawdziwe.

## 4. Rzeczywisty iloraz między kolejnymi liczbami całkowitymi

Niech $j<\tau<j+1$ przy $j\ge9$ lub przy $j\ge3$ i warunku z §3
dla $j$. Mamy (2) jednocześnie dla $j,j+1$. Dla $a<b$ piszemy
$$
s(a,b)=\frac{F(b)-F(a)}{b-a}
=\frac1{12}-\frac4{3(3a+1)(3b+1)} .
$$
Jeżeli $u\le s(j,\tau)$, wystarcza (2) z $j$. Jeśli
$u\ge s(\tau,j+1)$, wystarcza (2) z $j+1$.
Zatem do przekroczenia granicy H47 konieczne jest
$$
s(j,\tau)<u<s(\tau,j+1).
$$
Szerokość tego przedziału wynosi $4/[(3j+1)(3j+4)(3\tau+1)]$.
Także wewnątrz przedziału można uśrednić obie nierówności (2)
z wagami $j+1-\tau,\tau-j$. Otrzymujemy
$$
\boxed{\displaystyle
\kappa_{\rm P}\le 4t+\nu F(\tau)
+\nu\frac{4(\tau-j)(j+1-\tau)}{(3j+1)(3j+4)(3\tau+1)}.}
$$
Przy $j\ge9$ dodatkowy składnik nie przekracza $\nu/24304$.
Jest to oszacowanie błędu, a nie dowód jego znikania.
Przy $\tau\ge32$ z 048 wiemy już, że można ten składnik pominąć.

[Sprawdzian](sprawdz.py) kontroluje rachunek list, stałe i tożsamości
algebraiczne. Dokładne certyfikaty użyte w §§2–3 pozostają przy
wskazanych wyżej dowodach.
