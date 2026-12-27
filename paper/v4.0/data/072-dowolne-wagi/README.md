# 072 · Ostra granica dla dowolnego pakowania cykli nieparzystych

[Artykuł w PDF](../../pl/odd.pdf) zawiera też drugi dowód
nierówności lokalnej, który nie wymaga 216 certyfikatów.
[Formalizacja w Lean](Weights.lean) obejmuje rozwinięcie testu masy,
oszacowania defektu boku, sumowanie po skończonym zbiorze i równość
w średniej przy $3<W/b<4$. Przyjmuje jako hipotezy redukcję do wag
cykli, porównanie geometryczne z §4 i wcześniejsze granice obwodu.
Nie obejmuje pełnej klasyfikacji optymalnych pseudometryk.

## 1. Twierdzenie

Niech $G$ będzie skończonym grafem prostym z nieujemnymi wagami krawędzi
$w_e$ o sumie $W$. Dla prostych cykli nieparzystych $C$ dobierzmy
$\lambda_C>0$ tak, by $\sum_{C\ni e}\lambda_C\le w_e$ na każdej
krawędzi. Niech $b=\sum_C\lambda_C>0$. Dla [dopuszczalnych pseudometryk](../002-cykl/README.md)
zachodzi
$$
\boxed{\displaystyle \kappa_{\rm P}(G,w)\le W-b+\frac{b^2}{4(W-2b)}.} \tag{1}
$$
**Nie ma ograniczenia długości cykli.** Jeżeli $W>3b$, to równość
zachodzi wtedy i tylko wtedy, gdy podział na trzy klasy A, B, S daje
wagi $(W-2b,b,b)$ między odpowiednio AB, AS, BS. Wtedy
$\operatorname{MaxCut}(G,w)=W-b$ i każda optymalna pseudometryka
po pominięciu wierzchołków bez dodatniej wagi incydentnej i utożsamieniu
odległości zerowych ma trzy punkty. Po odpowiednim nazwaniu klas
$$
d_{AB}=1-u^2,\qquad d_{AS}=d_{BS}=(1+u)/2,\qquad u=\frac{b}{2(W-2b)}.
$$
Każdy pakowany cykl ma jeden wierzchołek w S. Pozostałe tworzą
ścieżkę o naprzemiennych barwach A, B.

Z pojemności krawędzi mamy $W\ge3b$. Gdy $W=3b$, wszystkie pakowane
cykle mają długość trzy i wyczerpują wagi. Tezę (1) daje suma testów
mas jednostkowych na tych trzech pozycjach. Opis trzech punktów
formułujemy wyłącznie przy $W>3b$.

[Twierdzenie 23 Wang, Cao, Li i Gao](https://arxiv.org/html/2611.37796v1#Thmtheorem23)
wymagało długości co najwyżej $2W/b-3$. W [067](../067-cztery/README.md)
usunęliśmy to założenie przy $W/b\ge4$. Poniżej usuwamy je
w pozostałym zakresie $3<W/b<4$. Dla każdego rzeczywistego
$h=W/b>3$ przykłady z [063, §3](../063-dlugosci/README.md) z jednym
trójkątem i dowolnie długim drugim cyklem $m>2h-3$ dają równość.

## 2. Redukcja do porównania dwóch cykli

Przyjmijmy $1<z=W/b-2<2$. Rozważmy dowolną dopuszczalną tabelę $d$
o średnicy $D>0$, bo dla $D=0$ nierówność jest ścisła.
Wprowadzamy oznaczenia z [068, §§2–3](../068-mieszanie/README.md).
W skali $p=d/D$ średnica wynosi 1. Piszemy
$$
s=\sqrt{1-D},\quad H=\frac{s}{1-s},\quad M_z=H+\frac{(zs-1/2)^2}{zD}.
$$
W pakowaniu istnieje trójkąt, bo w przeciwnym razie $W\ge5b$.
Wybieramy trójkąt $T$ o największym obwodzie $X$ wśród pakowanych
trójkątów. Obwody $X,Y$ liczymy w skali $p$.
Dla dowolnego dłuższego pakowanego cyklu $C$
długości $n=2l+1\ge5$ i obwodu $Y$ mamy
$$
e_T=X-2,\quad e_C=Y-2l,\quad x=1-e_T,\quad y=1-e_C,\quad
r=\frac{z-1}{2(l-1)}\in(0,1/2).
$$
Z 068 wystarczy wykazać
$$
(1-r)e_T+r e_C\le M_z,\qquad
\text{przy równości }e_T=M_z. \tag{2}
$$
Istotnie, reszta kombinacji wypukłej dotyczy samego $e_T\le M_z$.
Gdy $e_T=M_z$, [068, §5](../068-mieszanie/README.md) wraz
z [067, §2](../067-cztery/README.md) daje pełny opis równości
w (1), niezależnie od długości pozostałych cykli.

Jeżeli $y\ge x$, teza (2) wynika z $e_C\le e_T$. Dalej $0\le y<x$.
Przy $s\le1/4$ mamy $e_T<e_C\le H\le M_z$ z
[051](../051-srednica/README.md), a przy $s\ge1/2$ mamy $M_z>1$.
Załóżmy zatem $1/4<s<1/2$ oraz
$$
(1-r)e_T+r e_C\ge M_z. \tag{3}
$$
Pokażemy, że każdy bok trójkąta ma długość co najmniej $3/5$ i że
$x\le2/3$. Przy takich bokach udowodnimy nierówność
$$
F=\sum_{i\in T,\ j\in C}p_{ij}-lX-Y+l-1\ge0. \tag{4}
$$
Wtedy test (3) z [068](../068-mieszanie/README.md) dla $q=0,2r$
po uśrednieniu daje (2), włącznie z warunkiem równości.

## 3. Jak duży może być defekt boku trójkąta

Niech $\epsilon=H-e_T\ge0$ i $t=2s-1/2\in(0,1/2)$.
W [067, (3)](../067-cztery/README.md) uzyskaliśmy
$D(e_C-H)\le(l-1)t^2$. Dla $l=2$ używamy silniejszej granicy
$t^2/2$ z [004, (1)](../004-rownosc/README.md) dla parametru 2.
Wobec (3) mamy
$$
(1-r)D\epsilon+\frac{(zs-1/2)^2}{z}\le rD(e_C-H).
$$
Ponieważ $r<1/2$, stąd $D\epsilon\le t^2$.
Zatem $x=1-H+\epsilon<2/3$, gdyż
$$
D(H-1/3)-t^2=\frac{(4s-1)(7-8s)}{12}>0.
$$
Dla $l\ge3$ mamy $r\le(z-1)/4$. Korzystając z tego w lewej
stronie, dostajemy
$$
(5-z)D\epsilon\le 2(z-1)t^2-4(zs-1/2)^2/z. \tag{5}
$$
Dla $l=2$ oszacowanie wyrazu dodatniego po podzieleniu przez $1-r$
wynosi $(z-1)t^2/[2(3-z)]\le 2(z-1)t^2/(5-z)$.
Wyraz odejmowany jest wtedy co najmniej tak duży, więc (5) nadal zachodzi.

Połóżmy $v=t(1-t)$, $B=6+17v$ oraz $E=4v^2/B$.
**Z (5) wynika $D\epsilon\le E$.** Po rozwinięciu wystarczy
$$
(\tfrac14+v-E)z+1/z\ge 1+2v-5E.
$$
Współczynnik przy $z$ jest dodatni. Bierzemy średnią geometryczną,
bo
$$
4(\tfrac14+v-E)-(1+2v-5E)^2=E(3v-25E)=\frac{Ev(18-49v)}B\ge0
$$
przy $0\le v\le1/4$.

Niech $\eta_i$ oznacza defekt boku naprzeciw pozycji $i$ trójkąta,
czyli 1 minus długość w skali $p$. Niech $a=1/(2s)$.
W teście z [004, (1)](../004-rownosc/README.md) dajemy masę 1 na
każdej pozycji trójkąta i po $a-1$ na obu końcach średnicy $P,Q$.
W skali $p$ zapas do górnej granicy $(a+1/2)^2/D$ wynosi
$a\epsilon-(a-1)g_T\le a\epsilon$, gdzie $g_T\ge0$ jest w skali $p$.
Wiersz pozycji $i$ z tymi masami ma sumę
$$
R_i=X-1+\eta_i+(a-1)(p_{iP}+p_{iQ})\ge a+1-x+\eta_i.
$$
Dodając masę $h\ge0$ na pozycji $i$, otrzymujemy
$$
h(R_i-(a+1/2)/D)\le a\epsilon+h^2/(4D).
$$
Minimalizacja po $h>0$ daje $R_i\le (a+1/2)/D+\sqrt{a\epsilon/D}$,
także przy $\epsilon=0$ przez granicę. Ponieważ
$(a+1/2)/D=a+(1+H)/2$, wnioskujemy
$$
\eta_i\le \frac{1-H}{2}+\epsilon+\sqrt{a\epsilon/D}
\le \frac{1-H}{2}+\frac{E+\sqrt{aE}}D<\frac25. \tag{6}
$$

Ostatnią nierówność sprawdzamy następująco. Niech
$$
A=D\left(\frac25-\frac{1-H}2\right)=\frac{5+32t+12t^2}{80}.
$$
Mamy $A\ge1/16>1/24\ge E$ i wystarczy $(1/2+t)(A-E)^2>E$.
Przy $N=80B(A-E)$ wielomian
$P(t)=(1+2t)N^2-51200v^2B$ ma stopień 9. Wszystkie 16 współczynników
$$
2^9(1+w)^{15}P\left(\frac{w}{2(1+w)}\right)
$$
jest dodatnich, najmniejszy wynosi 460 800. Rachunek całkowity
zawiera funkcja `check_bound` w [sprawdzianie](sprawdz.py).
Podstawienie obejmuje $0\le t<1/2$. To kończy dowód (6).

## 4. Lemat o dwóch cyklach

Pracujemy teraz w dowolnej pseudometryce ptolemejskiej o średnicy
co najwyżej 1. Test masy nie jest potrzebny. Trójkąt $T$ ma pozycje
$a_0,a_1,a_2$ i boki $p_{a_j a_k}=1-\eta_i$ dla
$\{i,j,k\}=\{0,1,2\}$. Drugi cykl $C$ ma $2l+1$ pozycji $b_u$.
Pozycje mogą reprezentować ten sam punkt.

**Lemat.** Jeżeli $0\le y\le x\le2/3$ i $\eta_i\le2/5$ dla każdej
pozycji trójkąta, to zachodzi (4).

**Dowód.** Dla krawędzi $uv$ cyklu $C$ połóżmy
$$
\tau=1-p_{b_u b_v},\quad d'=1-\tau,\quad
f_i=p_{a_i b_u},\quad g_i=p_{a_i b_v},\quad P_i=f_i+g_i-d'.
$$
Z trójkąta $P_i\ge0$. Niech
$$
P_{uv}=\sum_iP_i,\quad G_{uv}=P_{uv}-1+x-\tau,\quad
S_{uv}=\sum_{i\ne j}f_i g_j-Xd'\ge0.
$$
Ostatnia nierówność sumuje trzy nierówności Ptolemeusza.
W [069, §4](../069-dwa-cykle/README.md) oszacowanie na $C_*$
uzyskaliśmy przed skorzystaniem z tamtych warunków (4).
Ponieważ $G_{uv}=2+x+2\tau-C_*$, dostajemy $3G_{uv}\ge x\tau$.
Bezpośrednio
$$
\sum_{uv\in C}G_{uv}=2F+x,\qquad
\sum_{uv\in C}\tau=y.
$$

Załóżmy nie wprost $F<0$. Mamy więc $0\le G_{uv}<x$ i $0\le\tau\le x$.
Na każdych trzech kolejnych krawędziach suma $P_{uv}$ jest mniejsza
od $x+3(1-x)+y\le 3-x=X$. Wykorzystamy oba sąsiedztwa badanej krawędzi.
Zdefiniujmy, pisząc $q_+=\max(q,0)$,
$$
w_i(f)=1-f_j-f_k,\quad z_i(f)=(-w_i(f)-\eta_i)_+,\quad
W(f)=\sum_i f_i(w_i(f))_+ .
$$
Wtedy
$$
3\tau<x+W(f)+W(g). \tag{7}
$$
Istotnie, na sąsiedniej krawędzi przy $b_u$ oznaczmy drugą kolumnę
przez $h_i$, a defekt tej krawędzi przez $r'$. Połóżmy $q_i=1-h_i$.
Ze średnicy i trójkąta $0\le q_i\le f_i+r'$. Suma trzech nierówności
Ptolemeusza daje
$$
\sum_i(f_j+f_k)q_i\le2\sum_i f_i-X+Xr'.
$$
Ponieważ $w_i(f)\le\eta_i$ i $\sum_i\eta_i=x$, stąd
$$
\sum_i q_i\le2\sum_i f_i-X+3r'+W(f).
$$
Wartość $P$ na tej krawędzi wynosi $\sum_i f_i-\sum_i q_i+3r'$
i jest co najmniej $X-\sum_i f_i-W(f)$. Dodajemy analogiczną
granicę po drugiej stronie i $P_{uv}=\sum_i(f_i+g_i)-3+3\tau$.
Porównanie z $X$ daje (7).

### Nierówność lokalna

Dla $L_i=w_i(f)+w_i(g)=2\tau-P_j-P_k$ wykażemy
$$
\sum_i (L_i)_+\le 2x\tau+2S_{uv}+
\sum_i\big[(1-g_i)z_i(f)+(1-f_i)z_i(g)\big]. \tag{8}
$$
Pełny certyfikat w liczbach całkowitych opisujemy w §5.
Wykorzystajmy teraz [069, (5)](../069-dwa-cykle/README.md).
Wzór ten wynika z porównania kroków 1 i 2 na cyklu. Działa
bez warunków (4) z tamtej notatki. Oznaczmy przez $B_i$ wielkość
nazwaną w 069 symbolem $L_i$, by odróżnić ją od obecnego $L_i$.
Po zsumowaniu (8) po krawędziach otrzymujemy
$$
\sum_i B_i\le(l-1)x+xy+\sum_{uv\in C}S_{uv}.
$$
W rachunku w [069, §3](../069-dwa-cykle/README.md) zachowujemy
sumę zapasów Ptolemeusza. Zamiast nierówności dla $XY$ dostajemy
tożsamość
$$
3F=(l-1)x+xy+\sum_{uv\in C}S_{uv}-\sum_i B_i .
$$
Otrzymujemy $F\ge0$, wbrew założeniu. To dowodzi lematu.

[Drugi dowód](../069-dwa-cykle/polaczenie.md) uzyskuje (8) bez
składnika $2S_{uv}$ przez rozdzielenie liczby dodatnich $L_i$.
Oba dowody korzystają z porównania kroków na cyklu i z (7).
Drugi nie wymaga certyfikatu z §5.

## 5. Dokładny certyfikat nierówności (8)

Dla każdej gałęzi obliczamy prawą stronę (8) minus lewą i wyrażamy
ją jako sumę nieujemnych składników z nieujemnymi współczynnikami.
Plik [certyfikat.json](certyfikat.json) przechowuje tylko liczby
całkowite. [Sprawdzian](sprawdz.py) odtwarza wszystkie współczynniki
wielomianów i porównuje je dokładnie.

### Pokrycie

Porządkujemy pozycje trójkąta, tak by $P_0\ge P_1\ge P_2$.
Wtedy $L_0\ge L_1\ge L_2$. Jeśli żaden $L_i$ nie jest dodatni,
(8) wynika z nieujemności prawej strony. W przeciwnym razie
niech $m\in\{1,2,3\}$ będzie liczbą dodatnich wyrazów.

* Dla $i<m$ wymagamy $L_i\ge0$ i wybieramy znaki pary
  $(w_i(f),w_i(g))$ spośród $(++),(+-),(-+)$. Dla $i\ge m$
  wymagamy $L_i\le0$ i wybieramy $(--),(+-),(-+)$. Każdy znak
  dopuszcza zero. Mamy po $3^3=27$ możliwości.
* Przy $m=1$ przez zamianę końców krawędzi zapewniamy
  $u=3(f_2-f_1+g_1-g_2)\ge0$. Mamy $u\le6$. Dzielimy $[0,6]$
  na sześć przedziałów jednostkowych. Dla $m=2,3$ zamiast tego
  zapewniamy $g_0\ge f_0$. Zamiana zachowuje wszystkie $P_i$.

Łącznie sprawdzamy $162+27+27=216$ gałęzi. Kolejność wyznacza
funkcja `cases`. Przypadki graniczne mogą należeć do kilku gałęzi.

### Wiersze dowodu

Funkcja `forms` buduje listę form liniowych, które muszą być nieujemne.
Są to stała 1, wszystkie dolne i górne ograniczenia odległości przez
0 i 1, wszystkie trójkąty na pięciu pozycjach, $G_{uv}$, $x-G_{uv}$,
$2-3x$, $x-\tau$, $2-5\eta_i$ oraz warunki porządku, znaków
i przedziałów danej gałęzi. Iloczyn dowolnych dwóch form z tej listy
jest nieujemny.

Druga lista obejmuje piętnaście nierówności Ptolemeusza na pięciu
pozycjach, $3G_{uv}-x\tau$, sześć wyrażeń postaci
$Z=(1-g_i)z_i(f)$ lub symetrycznych po zamianie $f,g$,
ich sześć ograniczeń $Z+(1-g_i)(w_i(f)+\eta_i)\ge0$ oraz
$x+W(f)+W(g)-3\tau$ z (7). Na ustalonej gałęzi w $W(f)$
zostają tylko składniki z oznaczeniem dodatnim. Wyrazy $Z$ traktujemy
jako odrębne symbole, a obydwie nierówności dla każdego z nich
wynikają z definicji dodatniej części.

Na każdą gałąź przypada mianownik $d_0>0$ i lista trójek liczb
$(i,j,k)$, gdzie $k>0$. Gdy $i=-1$, bierzemy $k$ razy wiersz $j$
z drugiej listy. Gdy $i\ge0$, bierzemy $k$ razy iloczyn wierszy
$i,j$ z pierwszej listy. Suma jest identycznie równa $d_0$ razy
różnicy stron z (8). Wszystkie 14 796 składników mają nieujemny
znak. Weryfikacja obejmuje wyraz stały, wszystkie jednomiany
stopnia 1 i 2 oraz sześć symboli $Z$. Do znalezienia współczynników
użyliśmy programowania liniowego i dokładnej eliminacji na liczbach
całkowitych. Weryfikacja nie korzysta z solvera ani z tolerancji.

## 6. Wniosek i odtworzenie

Lemat z §4 przy (6) daje (4), więc (2) rozstrzyga pozostały zakres.
Argument z §2 i wynik 067 dowodzą (1) i opisu równości.
W szczególności można wstawić $b=\omega$, gdzie $\omega$ jest
maksymalną wagą ułamkowego pakowania cykli nieparzystych.
Gdy $\omega=0$, wystarcza $\kappa_{\rm P}\le W$.

Z katalogu głównego projektu wykonaj

```powershell
python -B -X utf8 paper/v4.0/data/072-dowolne-wagi/sprawdz.py
python -B -X utf8 paper/v4.0/data/069-dwa-cykle/sprawdz.py
python -B -X utf8 paper/v4.0/data/068-mieszanie/sprawdz.py
python -B -X utf8 paper/v4.0/check.py
```

Ostatnie polecenie obejmuje także wcześniejsze certyfikaty dla 051
i 067. Kod sprawdza rachunki. Dowód połączenia poszczególnych kroków
jest w tekście.
