# Ścisłe maksimum lokalne na nieparzystej obręczy pięciokątów

Zacznijmy od cyklu o nieparzystej długości \(r=2k+1\ge3\).
Do każdej jego krawędzi dodajmy prywatną ścieżkę o czterech
krawędziach łączącą jej końce. Powstaje rozkład na \(r\) pięciokątów.
Niech \(Y(d)\) oznacza sumę ich obwodów dla pseudometryki \(d\).

Wybierzmy krawędź \(fg\) obręczy. Oznaczmy \(f,g\) jako A,
a pozostałe punkty obręczy naprzemiennie jako S i A, idąc od
\(f\) do \(g\) ścieżką omijającą \(fg\). Trzy prywatne punkty każdej
ścieżki oznaczmy B, A, B. Krawędź \(fg\) jest jedyną krawędzią
z końcami w tej samej klasie. Krawędzi A–B jest \(3r+1\), a krawędzi
A–S i B–S jest po \(r-1\).

**Twierdzenie.** Niech \(L=(3r+1)/(r-1)\) i \(s=1/(2L)\).
Pseudometryka \(d_0\) utożsamia wszystkie punkty każdej klasy i daje
między klasami odległości

\[
D_0=d_0(\mathrm A,\mathrm B)=1-s^2,\qquad
Q_0=d_0(\mathrm A,\mathrm S)=d_0(\mathrm B,\mathrm S)=\frac{1+s}{2}.
\]

Jest to ścisłe maksimum lokalne \(Y\) wśród dopuszczalnych
pseudometryk. Jego wartość wynosi \(4r+(r-1)^2/[4(3r+1)]\).

Twierdzenie dotyczy tabeli \(d_0\) z wybraną krawędzią \(fg\).
Sam graf ma zgodny podział. Aby go otrzymać, nadaj S jednemu
wierzchołkowi obręczy, a pozostałym nadaj naprzemiennie A i B.
Na prywatnej ścieżce do krawędzi o końcach A i B nadaj S środkowemu
punktowi. Dobierz pozostałe barwy tak, aby po usunięciu S uzyskać
naprzemienną ścieżkę. Na prywatnych ścieżkach do dwóch krawędzi
z końcem S nadaj naprzemiennie A i B, zaczynając od drugiego końca.
Zgodny podział daje sumę \(r\cdot49/12>Y(d_0)\), przy odległościach
\(35/36,7/12,7/12\) między klasami. [Granica dla jednego pięciokąta](../002-cykl/README.md)

## 1. Nierówności liniowe w punkcie \(d_0\)

Pseudometryka \(d_0\) spełnia nierówność Ptolemeusza, bo po
utożsamieniu odległości zerowych ma trzy punkty. Spełnia też
nierówności trójkąta, gdyż \(D_0\le 2Q_0\). W teście mas niech
masy klas wynoszą \(u,v,w\), a \(x=(u+v)/2\) i \(y=(u-v)/2\).
Luz testu wynosi

\[
\frac{(u+v+w)^2}{4}-D_0uv-Q_0(u+v)w
=(sx-w/2)^2+D_0y^2.
\]

Każdy rozkład mas o sumach klas \(L,L,1\) nasyca test.
Rachunek działa też przy \(s=1/6\) w zgodnym podziale.

Niech \(z_{ij}\) oznacza zmianę odległości dla pary oznaczonych
punktów. Rozważmy zmiany spełniające nieujemność tam, gdzie \(d_0=0\),
nierówności trójkąta aktywne w \(d_0\), liniowe części nierówności
Ptolemeusza aktywnych w \(d_0\) oraz testy mas o sumach klas
\(L,L,1\). Zapis testu mas dla zmian to \(\sum_{i<j} w_iw_jz_{ij}\le0\).
Wewnątrz każdej klasy \(z\) spełnia nierówności trójkąta.

Dla dwóch punktów A i dwóch punktów B aktywne są dwie nierówności
Ptolemeusza, w których po lewej stoi iloczyn dwóch odległości A–B.
Trzeci iloczyn zawiera dwie odległości zerowe w \(d_0\), więc jego
część liniowa znika. Dwie aktywne nierówności dają

\[
z_{ij}+z_{i'j'}=z_{ij'}+z_{i'j}
\quad(i,i'\in\mathrm A,\ j,j'\in\mathrm B).
\]

Tak samo jest dla par klas A–S i B–S. Wybierając po jednym
reprezentancie klas, możemy zapisać zmiany między klasami jako

\[
z_{ij}=a_i+b_j,\qquad
z_{i\ell}=c_i+e_\ell,\qquad
z_{j\ell}=f_j+g_\ell
\quad(i\in\mathrm A,\ j\in\mathrm B,\ \ell\in\mathrm S).
\]

Te zapisy działają również dla klasy jednoelementowej.
W czwórce \(i,i',j,\ell\) dwa niezerowe iloczyny w \(d_0\) to
\(D_0Q_0\). Trzeci iloczyn wnosi w części liniowej \(Q_0 z_{ii'}\).
Z obu aktywnych nierówności wynika więc

\[
|(c_i-\alpha a_i)-(c_{i'}-\alpha a_{i'})|
\le\alpha z_{ii'},\qquad \alpha=Q_0/D_0=\frac{L}{2L-1}.
\tag{1}
\]

Dla punktów B analogicznie otrzymujemy to oszacowanie dla
\(f_j-\alpha b_j\).

## 2. Rozkłady mas wewnątrz klas

Niech \(m=r-1\) i \(B_0=Lm\). Dla punktu \(i\) klasy A oznaczmy
przez \(b_i'\) liczbę jego krawędzi do B, a przez \(u_i'\) liczbę
krawędzi do S. Zdefiniujmy

\[
\mu_i=\frac{b_i'+\alpha u_i'}{m(L+\alpha)},\qquad
\gamma_i=\frac{L u_i'-b_i'}{L+\alpha}.
\]

Mamy \(\sum_i\mu_i=1\) i \(\sum_i\gamma_i=0\), a wkład klasy A
do zmian na krawędziach między klasami wynosi

\[
\sum_{i\in\mathrm A}(b_i'a_i+u_i'c_i)
=m\sum_{i\in\mathrm A}\mu_i(La_i+c_i)
 +\sum_{i\in\mathrm A}\gamma_i(c_i-\alpha a_i).
\tag{2}
\]

Dla klasy B stosujemy to samo z liczbą krawędzi do A zamiast do B.
W klasie S każdy punkt ma po dwóch sąsiadów z klas A i B.
Jej wkład do zmian na krawędziach między klasami to
\(m\sum_{\ell\in\mathrm S}(e_\ell+g_\ell)/k\).

Użyjmy w każdej klasie losowego wektora nieujemnych proporcji
o sumie 1. W A i B jego średnia ma wynosić \(\mu\), a w S weźmy
stałe proporcje \(1/k\). W testach mas pomnóżmy wektory z A i B
przez \(L\). Po uśrednieniu i pomnożeniu testów przez \(m/L\)
otrzymujemy wszystkie wyrazy z (2) zawierające \(\mu\), ich odpowiedniki
z B i cały wkład zmian z S. Wewnątrz A i B współczynnik przy
\(z_{ij}\) wynosi \(B_0\,\mathbb E[p_i p_j]\), gdzie \(p_i,p_j\)
są losowymi proporcjami. Wewnątrz S wynosi \(m/(Lk^2)\).
Addytywność zmian między klasami daje te współczynniki niezależnie
od tego, czy rozkłady klas losujemy niezależnie.

Pozostają wyrazy z \(\gamma_i\) w A i B oraz zmiana \(z_{fg}\).
W każdej z klas A i B rozdzielmy dodatnie \(\gamma_i\) między
punkty \(j\) z ujemnym \(\gamma_j\). Niech
\(\nu_j=-\gamma_j/\sum_{\gamma_h<0}(-\gamma_h)\). Przez (1) pozostały
wkład z \(\gamma\) jest najwyżej

\[
\sum_{\substack{\gamma_i>0\\\gamma_j<0}}\alpha\gamma_i\nu_j z_{ij}.
\tag{3}
\]

Dla zwykłej pary \(i,j\) wystarczy losować wektor o proporcjach
\(1/2,1/2\) z prawdopodobieństwem \(4\alpha\gamma_i\nu_j/B_0\).
Koszt w średniej wynosi \(2\alpha\gamma_i\nu_j/B_0\) dla każdego
końca. W A wszystkie zwykłe punkty z dodatnim \(\gamma_i\) mają
\((b_i',u_i')=(2,2)\). W B mają parę \((1,1)\). W obu przypadkach
stosunek łącznego kosztu do \(\mu_i\) to

\[
\frac{2\alpha(L-1)}{L(1+\alpha)}<1.
\]

W obu klasach punkty o ujemnym \(\gamma_j\) mają parę \((2,0)\).
Jeśli rozliczamy wszystkie ich koszty testami par, stosunek do
\(\mu_j\) wynosi \(2\alpha/L<1\).

## 3. Testy z oboma końcami \(fg\)

W A obręczowe końce \(f,g\) mają parę \((2,1)\), więc
\(\mu_f=\mu_g\), a \(\gamma_f=\gamma_g>0\). Zamiast przypisywać im
testy par, dla każdego punktu \(j\) o ujemnym \(\gamma_j\)
użyjmy proporcji \(p,p,1-2p\) na \(f,g,j\), gdzie

\[
p=\frac{1}{B_0\mu_f}=\frac{L+\alpha}{L(2+\alpha)}\in(1/4,1/2).
\]

Wybieramy ten wektor z prawdopodobieństwem \(\mu_f\nu_j/p\).
Zużywa to dokładnie dostępne średnie w \(f\) i \(g\).
Łączny wkład z pary \(fg\) wynosi \(B_0\mu_f p\,z_{fg}=z_{fg}\).
Dla każdego \(j\) współczynnik przy obu odległościach \(z_{fj}\)
i \(z_{gj}\) wynosi

\[
B_0\mu_f(1-2p)\nu_j=\alpha\gamma_f\nu_j.
\]

Pokrywa to odpowiednie składniki (3). Średnia zużyta w \(j\) na
jednostkę tego łącznego współczynnika to \(1/(2B_0p)<2/B_0\).
Zatem w \(j\) zostaje zapas obliczony dla testów par.

Zmniejszmy \(p\) o małe \(\varepsilon>0\) i odpowiednio zwiększmy
prawdopodobieństwa, zachowując średnie w \(f,g\). Punkty \(j\)
mają ścisły zapas, więc po tej zmianie nadal możemy dodać testy
skupione w pojedynczych punktach, aby uzyskać wymagane średnie.
Zysk dla każdego \(j\) względem dotychczasowych współczynników wynosi

\[
B_0\mu_f\varepsilon\nu_j[\,2(z_{fj}+z_{gj})-z_{fg}\,]
\ge B_0\mu_f\varepsilon\nu_j(z_{fj}+z_{gj}).
\]

Nierówność wynika z trójkąta wewnątrz klasy A. W pozostałych punktach
A i we wszystkich punktach B zostają dodatnie prawdopodobieństwa
testów skupionych. Wybierając małą część tych prawdopodobieństw,
możemy dodać dla każdej pary tych punktów jednej klasy test
z proporcjami \(1/2,1/2\), zachowując średnie. Dostajemy dodatni
współczynnik przy każdej takiej odległości. W S dodatnie współczynniki
daje wektor jednostajny.

Niech \(W(z)\) będzie sumą odległości wewnątrz wszystkich trzech klas.
Odległości od \(f,g\) do reszty A i odległość \(fg\) możemy ograniczyć
przez trójkąty z dowolnym punktem \(j\) o ujemnym \(\gamma_j\).
Wobec uzyskanych dodatnich współczynników istnieje \(c>0\), zależne
od \(r\), takie że uśredniony test daje

\[
Y(z)+cW(z)\le0.
\tag{4}
\]

## 4. Przejście od zmian liniowych do pseudometryk

Dowód (4) używa skończenie wielu testów mas. Razem z nieujemnością,
trójkątami i liniowymi częściami aktywnych nierówności Ptolemeusza
tworzą one skończony układ jednorodnych nierówności liniowych.
Z lematu Farkasa funkcjonał \(Y+cW\) jest nieujemną kombinacją lewych
stron tych nierówności zapisanych ze znakiem \(\le0\).

Weźmy dopuszczalną tabelę \(d\), połóżmy \(z=d-d_0\) i
\(\eta=\|z\|_\infty\), gdzie maksimum bierzemy po parach oznaczonych
wierzchołków. Nieujemność, testy mas i trójkąty użyte w kombinacji
dają dla \(z\) wartości niedodatnie. Trzeba oszacować tylko błąd
liniowych części Ptolemeusza.

Wybierzmy po jednym reprezentancie każdej klasy. Zbudujmy tabelę
\(\widetilde d\), w której klasa ma średnicę zero, a odległość
między klasami to rzeczywista odległość ich reprezentantów w \(d\).
Z trójkątów \(\|d-\widetilde d\|_\infty\le W(d)\), a
\(\|\widetilde d-d_0\|_\infty\le\eta\). Każdy wielomian Ptolemeusza
aktywny w \(d_0\) znika identycznie na przestrzeni takich tabel
trójklasowych. Istotnie, dwa iloczyny są tam identyczne, a trzeci
zawiera odległość wewnątrz klasy, albo wszystkie iloczyny znikają.
Wobec tego jego część liniowa w \(d_0\) zeruje się na różnicy
\(\widetilde d-d_0\).

Dla jednego iloczynu współrzędnych różnica między zmianą iloczynu
od \(\widetilde d\) do \(d\) a jego częścią liniową w \(d_0\)
ma moduł najwyżej \(2\eta W(d)\). Dwa czynniki w rozwinięciu to
odchylenie od \(d_0\) i odchylenie od \(\widetilde d\).
Wielomian Ptolemeusza ma trzy iloczyny. Jego część liniowa
w \(d_0\), obliczona w kierunku \(z\), jest więc najwyżej
\(6\eta W(d)\), bo sam wielomian w \(d\) jest niedodatni.
Po zsumowaniu kombinacji z (4) otrzymujemy dla pewnego \(C\ge0\)

\[
Y(d)-Y(d_0)+cW(d)\le C\eta W(d).
\]

Dla dostatecznie małego \(\eta\) i \(W(d)>0\) wynika ściśle
\(Y(d)<Y(d_0)\). Jeśli \(W(d)=0\), rzeczywista tabela pokrywa się
z tabelą trójklasową \(\widetilde d\). Test mas \(L,L,1\) daje wtedy
\(Y(d)\le Y(d_0)\), z równością tylko przy nasyceniu testu.
Masa w każdej klasie jest dodatnia,
więc pierwsza pochodna luzu względem każdej z trzech mas znika.
Oznaczając odległości A–B, A–S i B–S przez \(a,b,c'\), dostajemy
\(La+b=La+c'=L+1/2\) i \(L(b+c')=L+1/2\). Stąd \(d=d_0\).

W dowodzie odległości i normę liczymy na oznaczonych wystąpieniach.
Gdy dwa wystąpienia wskazują ten sam punkt, ich odległość jest
zerowa. W teście mas ich masy sumują się w tym punkcie. Dowód
stosuje się więc też do metryk na zbiorze punktów po utożsamieniu,
jeśli odczytana na wystąpieniach tabela leży w opisanym otoczeniu.
Utożsamienie między różnymi klasami \(d_0\) nie może wystąpić
w otoczeniu o promieniu mniejszym od \(Q_0\).
