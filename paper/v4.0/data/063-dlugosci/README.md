# 063 · Pakowanie bez ograniczenia najdłuższego cyklu

**Aktualizacja.** [067](../067-cztery/README.md) obniża próg do 4
i daje krótszy dowód warunków równości.

## 1. Wynik

Niech $G$ będzie skończonym grafem prostym z wagami $w_e\ge0$ o sumie $W$.
Pakujemy dowolne proste cykle nieparzyste $C_j$ o długościach $m_j=2k_j+1$.
Ich wagi $\lambda_j>0$ spełniają
$\sum_{j:e\in C_j}\lambda_j\le w_e$ na każdej krawędzi. Oznaczmy
$b=\sum_j\lambda_j>0$.

**Twierdzenie.** Jeżeli $W/b\ge17/4$, to
$$
\boxed{\displaystyle
\kappa_{\rm P}(G,w)\le W-b+\frac{b^2}{4(W-2b)}.} \tag{1}
$$
Równość zachodzi wtedy i tylko wtedy, gdy istnieje trójpodział A, B, S
o wagach między klasami $(W-2b,b,b)$ odpowiednio dla AB, AS, BS.
Wtedy $\operatorname{MaxCut}(G,w)=W-b$ i każda optymalna pseudometryka
po utożsamieniu odległości zerowych ma na aktywnych wierzchołkach trzy
punkty o odległościach $1-u^2,(1+u)/2,(1+u)/2$ dla $u=b/(2(W-2b))$.
Aktywne są wierzchołki incydentne z krawędzią o dodatniej wadze.

W [twierdzeniu 23 Wang, Cao, Li i Gao](https://arxiv.org/html/2611.37796v1#Thmtheorem23)
granicę (1) uzyskano przy $m_j\le 2W/b-3$ dla każdego $j$.
W nowym zakresie wystarczy ograniczenie średniej wynikające z pojemności.
Przy $3<W/b<17/4$ pozostaje w mocy [004](../004-rownosc/README.md)
z ograniczeniem na najdłuższy cykl.

## 2. Uśrednianie

Połóżmy $z=W/b-2\ge z_0=9/4$. Ustalmy dopuszczalną tabelę odległości
jak w [045](../045-wzor/README.md). Jej średnicę piszemy jako
$D=1-s^2$, $s\ge0$. Przy $D=0$ nierówność jest ścisła.
W pozostałych przypadkach dla cyklu o obwodzie $Y$ przyjmijmy
$$
e=Y/D-2k,\qquad H=\frac{s}{1-s},\qquad
M_v=\frac{(v+1)s^2+1/(4v)}D.
$$
Średnią liczymy z wagami $\lambda_j/b$. Ograniczając niewykorzystaną
wagę krawędzi przez średnicę, otrzymujemy
$$
2\mathbb E k+1\le W/b=z+2,\qquad
\sum_{ij}w_{ij}d_{ij}\le bD(z+1+\mathbb E e).
$$
Wystarczy wykazać $\mathbb E e\le M_z$, bo
$bD(z+1+M_z)=W-b+b/(4z)$.

Przy $s\le1/4$ oszacowanie [051](../051-srednica/README.md) daje
$$
e\le H,\qquad M_z-H=\frac{(2zs-1)^2}{4zD}.
$$
Przy $s\ge1/2$ jest $e\le1<M_z$, bo $z>1$.

Rozważmy $1/4\le s<1/2$. Niech
$$
a=\frac1{2s},\quad f(v)=\frac{(v-a)_+^2}{v},\quad c=4a^2-2a-2.
$$
Mamy $1<a\le2$. Dla $v\ge a$ zachodzi $M_v=H+s^2 f(v)/D$,
a ponadto $1=H+s^2c/D$. W [004, (1)](../004-rownosc/README.md)
można wziąć $v=\max(a,k)$ zamiast $z$. Wobec tego
$$
e\le H+\frac{s^2}D\varphi(k),\qquad
\varphi(k)=\min\{f(k),c,f(r)\}. \tag{2}
$$
Tu $r$ pochodzi z poniższej tabeli. Dodatkowe ograniczenie $e\le M_r$
dają [054](../054-dalsza-srednica/README.md) dla pierwszego wiersza
i [058](../058-srednica-ogolna/README.md) dla kolejnych o skończonym $r$.
W ostatnim wierszu pomijamy $f(r)$.

| Początek zakresu $s$ | Koniec | $r$ |
|---:|---:|---:|
| 0,250 | 0,277 | 2 |
| 0,277 | 0,310 | 2,50 |
| 0,310 | 0,325 | 2,82 |
| 0,325 | 0,335 | 2,93 |
| 0,335 | 0,345 | 3,25 |
| 0,345 | 0,360 | 3,48 |
| 0,360 | 0,370 | 3,85 |
| 0,370 | 0,374 | 3,96 |
| 0,374 | 0,377 | 4 |
| 0,377 | 0,500 | $\infty$ |

**Lemat.** Dla całkowitego $k\ge2$ zachodzi
$$
\frac{\varphi(k)}{k-1}
<\frac{2f(z_0)}{z_0-1}\le\frac{2f(z)}{z-1}. \tag{3}
$$

**Dowód.** Dla $v\ge z_0$ pochodna $f(v)/(v-1)$ ma znak
$(2a-1)v-a>0$. To daje drugą nierówność.
Dla $k=2$ lub $r=2$ korzystamy z $\varphi(k)\le f(2)\le f(z_0)$
i $z_0-1<2$. Pozostają $k\ge3$, $r>z_0$.
Iloraz $f(v)/f(z_0)$ dla ustalonego $v\ge z_0$ jest niemalejący
względem $a\in[1,2]$, bo $(v-a)/(z_0-a)$ jest niemalejący.
To samo dotyczy $c/f(z_0)$, gdyż $c\ge0$ rośnie, a mianownik maleje.
Wystarczy więc sprawdzić lewy koniec każdego przedziału $s$.

W kolumnach $k=3,4$ sprawdzamy
$(z_0-1)\min(f(k),c,f(r))/(2(k-1)f(z_0))$.
Dla $k\ge5$ sprawdzamy wspólną górną granicę
$(z_0-1)\min(c,f(r))/(8f(z_0))$.
Każda z tych liczb jest mniejsza od $499/500$.
Są to łącznie 27 porównań liczb wymiernych w [sprawdzianie](sprawdz.py).
To kończy dowód (3).

Ponieważ $\varphi(1)=0$, z (3) i $\mathbb E(k-1)\le(z-1)/2$
mamy $\mathbb E\varphi(k)<f(z)$. Ścisłość przy samych $k=1$ wynika
z $f(z)>0$. Po wstawieniu do (2) otrzymujemy $\mathbb E e<M_z$.

## 3. Równość i ostrość

Równość wymaga $s=1/(2z)<1/4$, na każdym cyklu dodatniej wagi
$e=H$, a na każdej krawędzi o niewykorzystanej wadze $d_{ij}=D$.
Istnieje cykl o $k<z$, bo $\mathbb E k\le(z+1)/2<z$.
Są to dokładnie przesłanki argumentu z
[056, §3](../056-parzyste/README.md) od słów „Wobec tego”.
Krótki cykl wyznacza jedyną parę średnicową i trzeci punkt.
Dla $k\le z$ stosujemy [004, §4](../004-rownosc/README.md).
Dla $k>z$ w części „Długi cykl” w 056 użyto wyłącznie $z>2$,
$s=1/(2z)$, $e=H$ i jednoznaczności pary średnicowej.
W szczególności nie jest wymagane, by cykle były rozłączne.
W każdym cyklu jeden wierzchołek trafia do S, a pozostałe
naprzemiennie do A i B. Po zsumowaniu z wagami daje to wymagany profil.
W drugą stronę wystarczy tabela z [002](../002-cykl/README.md).
Cięcie B przeciwko A i S osiąga $W-b$, a cykle wymuszają co najmniej $b$
straty na każdym cięciu. Dla dowolnych wag nie wnioskujemy całkowitości $b$.

**Przykłady poza warunkiem na długość.** Ustalmy dowolne rzeczywiste
$h\ge17/4$, $b>0$. Weźmy dwa cykle o długościach 3 i nieparzystej
$m>2h-3$ z jednym wspólnym wierzchołkiem. Wagi wszystkich krawędzi
pierwszego cyklu oraz samego cyklu ustalamy na $b(m-h)/(m-3)$.
W drugim cyklu bierzemy $b(h-3)/(m-3)$. Wtedy $W=bh$.
Wspólny wierzchołek kładziemy w S, a resztę na przemian w A i B.
Równość zachodzi dla dowolnie dużego $m$. Oba cykle są konieczne do
uzyskania tej wagi pakowania, bo są jedynymi cyklami prostymi grafu.

**Wniosek obliczeniowy.** Jeżeli $\omega$ jest największą wagą
ułamkowego pakowania cykli nieparzystych i $W>0$, w (1) można wziąć
$b=\min(\omega,4W/17)$, w razie potrzeby skalując wagi. Przy $b=0$
wystarczy $d_{ij}\le1$. Jest to najlepszy wybór w podanym zakresie,
gdyż pochodna prawej strony po $b$ wynosi $-1+u+2u^2<0$.
