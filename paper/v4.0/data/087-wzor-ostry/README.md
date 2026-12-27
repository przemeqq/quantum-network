# 087 · Ostre wzory dla pakowań przy każdej długości od 4

## 1. Co maksymalizujemy

Niech $n\ge4$, $T>0$, $0\le 2\nu\le T$. Rozważamy dowolną
skończoną listę cykli długości $n$ z wagami $c_i\ge0$ o sumie $T$,
w skończonym grafie prostym. Waga krawędzi to suma wag cykli,
w których się znajduje. Zgodność i niezgodność podrodziny definiujemy
[jak w 083](../083-wszystkie-pakowania/README.md).
Ważymy niezgodne podrodziny o rozłącznych krawędziowo cyklach
tak, by całkowite obciążenie każdego cyklu nie przekraczało $c_i$.
Wymagamy, aby suma wag podrodzin wynosiła co najmniej $\nu$.

Przez $P_n(T,\nu)$ oznaczamy maksimum $\kappa_{\rm P}$ w tej klasie.
Model i test mas opisano w [002](../002-cykl/README.md).
To wartość ekstremalna dla klasy grafów. Poszczególny graf może
mieć mniejszą wartość.

## 2. Twierdzenie

$$
\boxed{\displaystyle
 P_n(T,\nu)=
 \begin{cases}
 nT-2\nu+\dfrac{\nu^2}{nT-4\nu},& n\ \text{parzyste},\\[6pt]
 4T+\dfrac{(T-2\nu)^2}{2T+4\nu},& n=5,\quad 2\nu\le T\le3\nu,\\[6pt]
 (n-1)T+\dfrac{(T-\nu)^2}{4((n-2)T+\nu)},&\text{pozostałe nieparzyste }n .
 \end{cases}}                                                     \tag{1}
$$

Każdą wartość osiąga spójny przykład, w którym wszystkie cykle
są rozłączne krawędziowo, a optymalna waga pakowania jest dokładnie
$\nu$. Jeżeli $T,\nu$ są całkowite, można wymagać, aby wszystkie
cykle miały wagę jednostkową. Również dla rozkładów jednostkowych
o niecałkowitej wadze pakowania (1) daje górną granicę.
Nie twierdzimy, że w tej ostatniej klasie przy każdym ułamkowym
$\nu$ zachodzi równość.

### Dowód

Wystarczy rozpatrzyć pakowanie wagi dokładnie $\nu$, zmniejszając
w razie potrzeby wszystkie jego wagi w jednakowym stosunku.
Dla wszystkich wierszy poza drugim tezę wraz z konstrukcjami daje
[083](../083-wszystkie-pakowania/README.md).
Przy $n=5$, $2\nu\le T\le3\nu$ piszemy
$$
 p=3\nu-T,\quad r=T-2\nu,\quad T=2p+3r,\quad \nu=p+r .
$$
Konstrukcja z [083, §6](../083-wszystkie-pakowania/README.md)
ma wagi między trzema klasami $(8p+10r,2r,2r)$.
Daje to dolną granicę $4T+r^2/(8p+10r)$, z zachowaniem obu końców
przedziału przez §5 tej samej pracy.

Dla górnej granicy ustalamy dopuszczalną tabelę i wybieramy jeden
parametr $a\in[0,1/10]$ z [084, §1](../084-para-piec/README.md).
W tej pracy dowodzimy, że każda niezgodna para użyta w pakowaniu
ma sumę obwodów co najwyżej $8-8a^2$. Dla każdego cyklu mamy
$Y_C-4\le2a-2a^2$ i dla każdej użytej podrodziny $I$ rozmiaru $m\ge4$
$$
 \sum_{C\in I}(Y_C-4)\le(m-2)(2a-2a^2)-8a^2.                    \tag{2}
$$
Pozostają trójki. Dla $a=0,1/10$ teza również wynika z 084.
Gdy $0<a<1/10$, nierówność (2) dla $m=3$ dowodzimy w dwóch krokach.

| Parametr | Dowód | Kontrola |
|---|---|---|
| $0<a\le1/14$ | [085](../085-piec-male-a/README.md) | Nierówności dla trzech typów przeszkód i sprawdzian stałych |
| $1/14\le a<1/10$ | [086](../086-piec-duze-a/README.md) | Certyfikat 25 drzew na 12 układach, 257 liści |

Mnożymy (2), także dla $m=2$, przez wagi podrodzin i sumujemy.
Za niewykorzystaną część pojemności cyklu doliczamy najwyżej
$2a-2a^2$ na jednostkę. Otrzymujemy
$$
 \begin{aligned}
 \sum_C c_C Y_C
 &\le4T+2ra-(8p+10r)a^2\\
 &=4T+\frac{r^2}{8p+10r}
       -(8p+10r)\left(a-\frac{r}{8p+10r}\right)^2 .
 \end{aligned}
$$
Ponieważ $8p+10r=2T+4\nu$, jest to drugi wiersz (1).
Przy $T=3\nu$ oba wzory nieparzyste dają $4T+\nu/10$.
Wszystkie wzory są ściśle malejące w $\nu$ przy ustalonym $T$,
więc w przykładach osiągających granicę nie istnieje większe pakowanie.

## 3. Kontrola liczb

| $n$ | $T$ | $\nu$ | $P_n(T,\nu)$ | Strata względem osobnych cykli |
|---:|---:|---:|---:|---:|
| 4 | 2 | 1 | $25/4$ | $7/4$ |
| 4 | 5 | 2 | $49/3$ | $11/3$ |
| 5 | 2 | 1 | $8$ | $1/6$ |
| 5 | 3 | 1 | $12+1/10$ | $3/20$ |
| 5 | 5 | 2 | $20+1/18$ | $13/36$ |
| 7 | 5 | 2 | $30+1/12$ | $1/6$ |

Dla jednej niezgodnej podrodziny wagi jeden odzyskujemy
[045](../045-wzor/README.md), w tym wyjątek dla dwóch pięciokątów.
Dla pojedynczego kwadratu nie ma niezgodnej podrodziny.
Przy $T=1,\nu=0$ jego wartość to $4$, a poprawka względem
maksymalnego cięcia wynosi zero.

[Osobny wynik dla cykli nieparzystych o różnych długościach](../072-dowolne-wagi/README.md)
używa pakowania pojedynczych cykli z pojemnościami na krawędziach.
Nie należy podstawiać jego wagi $b$ za $\nu$ w tym twierdzeniu.
Wszystkie powyższe twierdzenia dotyczą $\kappa_{\rm P}$.
Wnioski o randze tensorów wymagają dodatkowych warunków.

[Przypadki równości dla $2\nu\le T<3\nu$](rownosc.md) opisują
strukturę wszystkich optymalnych tabel w tym przedziale.
