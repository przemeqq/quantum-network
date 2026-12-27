# H47 dla parzystych cykli. Zakres większego s

Niech graf prosty rozkłada się na $t\ge1$ cykli $C_n$, gdzie $n\ge4$ jest
parzyste. Używamy pakowania z [046](../../046-pakowanie/README.md).
Niech $\nu$ będzie jego wagą, a $D$ średnicą dopuszczalnej pseudometryki
$d$. Kładziemy $s=\sqrt{1-D}$.

Zachodzi
$$
\sum_{e\in E(G)}d(e)\le nt-2\nu+\frac{\nu^2}{nt-4\nu}
$$
w następujących zakresach:

- $n\ge6$ oraz $s\ge1/4$.
- $n=4$ oraz $s\ge s_* = 0{,}28681640149\ldots$. Dokładna definicja
  $s_*$ znajduje się w §3.
- $n=4$, $\nu=t/2$ oraz $s\ge1/4$.

## 1. Rozliczenie obwodów

Dla $\nu=0$ każda krawędź ma długość co najwyżej 1. Dla $D=0$
suma znika. Dalej zakładamy $D>0$ i $\nu>0$. Oznaczamy
$$
W=nt,\qquad b=2\nu,\qquad z=W/b-2\ge n-2.
$$
Każdy blok niedwudzielny ma co najmniej dwa cykle bazowe. Możemy
go zastąpić zawartym w nim blokiem minimalnym z tą samą wagą.
Suma krawędzi w bloku jest eulerowska i ma parzystą liczebność.
Po odjęciu prostego cyklu nieparzystego zostaje graf eulerowski
o nieparzystej liczbie krawędzi, więc zawiera drugi taki cykl.
Obu cyklom przypisujemy wagę bloku. Uśredniamy po cyklach
nieparzystych, dzieląc ich wagi przez $b$. Uśredniając po blokach,
dzielimy wagi przez $\nu$.

Dla cyklu nieparzystego długości $2k+1$ i obwodu $Y$ piszemy
$e=Y/D-2k$. Z [004, (1)](../../004-rownosc/README.md) oraz
ograniczenia przez średnicę mamy
$$
e\le\min\left(1,\inf_{L\ge k}M_L\right),
\qquad
M_L=\frac{(L+1)s^2+1/(4L)}{D}.
$$
Suma niewykorzystanych wag krawędzi wnosi najwyżej swój iloczyn
przez $D$. Zatem suma długości wynosi co najwyżej
$bD(z+1+\mathbb E e)$. Do tezy wystarczy $\mathbb E e\le M_z$.
Dla $s\ge 1/2$ mamy $M_z\ge1$ przy każdym $z\ge2$.

Dalej $1/4\le s\le1/2$. Definiujemy
$$
a=\frac{1}{2s}\in[1,2],\quad f_a(v)=\frac{(v-a)_+^2}{v},\quad
c(a)=4a^2-2a-2,\quad \phi_a(v)=\min(f_a(v),c(a)) \quad(v\ge1).
$$
Dla $L\ge a$ mamy $M_L=s/(1-s)+(s^2/D)f_a(L)$.
Minimum po $L\ge k$ przypada w $L=\max(k,a)$.
Odjęcie $s/(1-s)$ i podzielenie przez $s^2/D$ sprowadza
wystarczający warunek do
$$
\mathbb E\phi_a(k)\le f_a(z). \tag{1}
$$

## 2. Granica z liczby krawędzi bloku

Funkcja $f_a$ jest niemalejąca i wypukła. Jej pochodna dla $v>a$
to $1-a^2/v^2$, więc $f_a$ i $\phi_a$ mają stałą Lipschitza 1.
W bloku o $m$ cyklach bazowych indeksy $k_1,k_2$ spełniają
$k_1+k_2\le nm/2-1$. Zmniejszamy je, zachowując $k_i\ge1$,
aż ich suma wyniesie co najwyżej $n-1$. Łączne zmniejszenie
wynosi najwyżej $n(m-2)/2$. Dla indeksów o sumie co najwyżej
$n-1$ wypukłość daje sumę wartości $f_a$ co najwyżej
$f_a(1)+f_a(n-2)=f_a(n-2)$. Stąd
$$
\frac{\phi_a(k_1)+\phi_a(k_2)}2
\le \frac{f_a(n-2)}2+\frac{n(m-2)}4.
$$
Ograniczenia pakowania dają $\mathbb E m\le t/\nu=2(z+2)/n$.
Po uśrednieniu otrzymujemy
$$
\mathbb E\phi_a(k)\le\frac{f_a(n-2)}2+\frac{z-(n-2)}2. \tag{2}
$$
Dla $n\ge6$ pochodna $f_a$ na $[n-2,\infty)$ wynosi co najmniej
$3/4$, więc (2) daje (1). Dla $n=4$ i $z=2$ również wystarczy (2).
Ogólnie dla $n=4$ nierówność (2) daje (1) przy
$a\le 4(\sqrt2-1)$, czyli $s\ge (\sqrt2+1)/8$.
Rzeczywiście, dla $z\ge2$ mamy
$$
f_a(z)-f_a(2)/2-(z-2)/2
\ge(\sqrt2-1)a-a^2/4.
$$
Wynika to z $z/2+a^2/z\ge\sqrt2a$.

## 3. Zbilansowane pary dla kwadratów

Weźmy minimalny niedwudzielny blok $m$ kwadratów. Na każdym
kwadracie ustalamy pomocnicze kolorowanie dwoma kolorami.
Niewiadome to barwa każdego wierzchołka oraz wybór, czy odwrócić
barwy na danym kwadracie. Każdy wpis wierzchołka w kwadrat daje
równanie parzystości wiążące te dwie niewiadome. Układ jest sprzeczny.
Jeśli suma etykiet na każdym prostym cyklu grafu wpisów jest parzysta,
to przypisanie wzdłuż drzewa rozpinającego w każdej składowej
rozwiązuje układ. Istnieje więc prosty cykl w grafie wpisów
o nieparzystej sumie etykiet. Przechodzi przez wszystkie $m$
kwadratów, bo inaczej ich podzbiór byłby niedwudzielny.

W każdym kwadracie wybieramy jedną z dwóch ścieżek między
punktami styku ze wskazanym cyklem wpisów. Ich długości to
$2,2$ albo $1,3$. Liczba kwadratów z parą $1,3$ jest nieparzysta.
W połowie takich kwadratów po zaokrągleniu w dół wybieramy długość 1,
w pozostałych długość 3. Ścieżki tworzą obchód długości $2m+1$,
a ich dopełnienia obchód długości $2m-1$. Obchody są rozłączne
krawędziowo. Z każdego bierzemy prosty cykl nieparzysty. Dwa indeksy
spełniają więc odpowiednio $k_1\le m-1$ i $k_2\le m$.

Definiujemy $F_m=(\phi_a(m-1)+\phi_a(m))/2$ oraz
$B=f_a(2)/2=(2-a)^2/4$. Mamy $F_2\le B$.
Jeśli liczba $r\ge0$ spełnia
$$
F_m\le B+2r(m-2) \quad(m\ge2), \tag{3}
$$
to $\mathbb E\phi_a(k)\le B+r(z-2)$.
Dla $0\le r<1$ z $f_a(z)=z-2a+a^2/z$ oraz
$(1-r)z+a^2/z\ge2a\sqrt{1-r}$ wynika
$$
f_a(z)-B-r(z-2)\ge
G(a,r)=2a\sqrt{1-r}+2r-a-1-a^2/4. \tag{4}
$$
Wystarczy wykazać (3) i $G(a,r)\ge0$.

- Przy $1\le a\le8/5$ działa (2), bo $8/5<4(\sqrt2-1)$.
- Przy $8/5\le a\le87/50$ bierzemy $r=391/1000$. Dla $m\ge11$
  mamy $F_m\le c(87/50)<18r$. Dla $3\le m\le10$ dzielimy
  zakres $a$ na siedem przedziałów $[i/50,(i+1)/50]$.
  Na każdym przedziale $[u,v]$ górna granica na $F_m$ to
  $(\min(f_u(m-1),c(v))+\min(f_u(m),c(v)))/2$, a $B\ge f_v(2)/2$.
  [Sprawdzian](sprawdz.py) potwierdza (3) przez 56 porównań
  na ułamkach. Funkcja $G(a,r)$ maleje tutaj w $a$, bo
  $\sqrt{1-r}<4/5$. Na prawym końcu przedziału jest dodatnia,
  co sprawdzamy po podniesieniu dodatnich stron do kwadratu.
- Przy $87/50\le a\le7/4$ bierzemy
  $$
  R(a)=\frac{5-2a+(65/18)a^2}{32}.
  $$
  Tu $F_2=B$ oraz $f_a(9)\le c(a)\le f_a(10)$.
  Wobec tego $R(a)=(F_{10}-B)/16$.
  Dla $m\ge11$ mamy $(F_m-B)/(2(m-2))\le (27/4)/18=3/8<R(a)$.
  Dla $3\le m\le9$ sprawdzian stosuje tę samą granicę co wyżej
  na całym przedziale $[87/50,7/4]$ i porównuje z $R(87/50)$.

Niech $a_*$ będzie jedynym rozwiązaniem $G(a,R(a))=0$
w przedziale $[87/50,7/4]$. Funkcja $R$ rośnie. W tym
przedziale $\sqrt{1-R(a)}<4/5$, więc obie pochodne cząstkowe
$\partial_a G$ i $\partial_r G$ są ujemne przy $r=R(a)$.
Sprawdzian potwierdza dodatni i ujemny znak na końcach
oraz zawęża położenie zera. W konsekwencji dla $s\ge s_*:=1/(2a_*)$
nierówności (3)–(4) dają (1).

## 4. Ostrość w modelu długości

Długości $2m\pm1$ można osiągnąć dla każdego $m\ge2$.
Na pierścieniu $m$ punktów styku łączymy każdą kolejną parę dwiema
ścieżkami o rozłącznych wnętrzach. W jednym miejscu mają długości $1,3$,
a w pozostałych $m-1$ miejscach długości $2,2$. Każda para tworzy
kwadrat. Dla $m=2$ używamy dwóch par ścieżek między tymi samymi
punktami styku. Wybierając jedną ścieżkę z każdej pary i potem
ich dopełnienie, otrzymujemy dwa proste cykle długości $2m\pm1$.
Usunięcie dowolnego kwadratu rozcina pierścień. Pozostałe kwadraty
można kolejno dwukolorować, uzgadniając barwę we wspólnym punkcie.
Blok jest zatem minimalny.

Dla $a_*<a\le7/4$ ustawmy $z=a/\sqrt{1-R(a)}\in[2,18]$.
Weźmy bloki o rozmiarach 2 i 10. Ich wagi po normalizacji to
$1-(z-2)/16$ i $(z-2)/16$. Niech oba indeksy w każdym bloku
przyjmują górne wartości z §3. Wtedy
$\mathbb E\phi_a(k)=B+R(a)(z-2)>f_a(z)$ na mocy (4)
z równością w kroku pierwiastkowym.

Dla $7/4\le a\le2$ używamy tych samych rozmiarów bloków
przy $z=9/4$ i wadze $1/64$ bloku dziesięciu kwadratów.
W punkcie $a=7/4$ sprawdzian daje
$f_a(9/4)<(63B+F_{10})/64$. Dalej pochodna $f_a(9/4)$
względem $a$ wynosi co najwyżej $-2/9$.
Pochodna $B$ jest co najmniej $-1/8$ i każdy składnik
$F_{10}$ maleje w tempie co najwyżej 2. Wynika to
z pochodnej $f_a$ względem $a$ i z tego, że $c$ rośnie.
Różnica $f_a(9/4)-(63B+F_{10})/64$ zatem ściśle maleje.
Próg $s_*$ jest w tym sensie dokładny dla (1).
Analiza ostrości dotyczy danych o długościach cykli. Wspólna
pseudometryka wprowadza dodatkowe ograniczenia na ich obwody.

Uruchomienie z katalogu repozytorium

```powershell
python -B paper/v4.0/data/053-mala-srednica/parzyste-duze-s/sprawdz.py
```
