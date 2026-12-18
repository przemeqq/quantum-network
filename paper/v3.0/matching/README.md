[English (canonical)](#english) · [Polski (tłumaczenie)](#polski) · [v3.0](../README.md)

## English

### Two certificates for triangle matching

This supplement gives separately constructed certificates for both inequalities (9) in Section 6 of M. Grenfell’s [The limiting Ptolemaic gap for triangle decompositions](https://hexagonmath.org/2612.03155v1). An OpenAI model generated the coefficients from scratch by semidefinite programming. Part I of the cubic paper uses these inequalities in Section 3. The sharp uniform $11/20$ proof uses its own local inequalities. [Cubic preprint](../cubic/README.md) · [Lean proof of the uniform bound](../../../FORMALIZATION.md)

Run the verifier from this directory with Python 3 and assertions enabled. The standard library suffices.

~~~sh
python3 verify_matching.py
~~~

### Inequalities checked

Let $d$ be a Ptolemaic pseudometric on six positions satisfying $4\sum_{i \lt j} w_i w_j d_{ij}\le(\sum_i w_i)^2$ for all $w_i\ge0$. The points may coincide. Let $\delta_{ijk}=9/4-d_{ij}-d_{ik}-d_{jk}$ and $s=\delta_{012}\le\delta_{345}$. Assume that $d_{03}+d_{14}+d_{25}$ is the least sum among the six matchings from positions $345$ to $012$. Ties are allowed. Each row gives a strict inequality

```math
\delta_{345}+a s+b(d_{13}-d_{03})+\frac{d_{02}-d_{12}}{16}>q.
```

| Code | $a$ | $b$ | $q$ | Leaves |
|---|---|---|---|---|
| G | $5/2$ | $1/4$ | $7/40$ | 5 |
| M | $3/2$ | $23/100$ | $3/20$ | 6 |

### How the check works

The verifier assumes that the selected inequality fails. It multiplies the right side minus the left side by 400 and adds the resulting expression to the nonnegative affine forms from the hypotheses. At each tree branch it adds either $b' d_{ij}-a'\ge0$ or $b' d_{ij}-a'\le0$. These two cases exhaust the possibilities.

Each leaf forms a positively weighted sum of products of two affine forms, Ptolemy slacks and two three-point tests. With $x=d_{ij}, y=d_{ik}, z=d_{jk}$, the tests are $4z\delta_{ijk}-(x-y)^2$ and $1-z-(x+y-1)^2$. The first follows from the mass inequality with weights $(1,1+u,1-u)$ for $u=(x-y)/(2z)$. The triangle inequality gives $|u|\le1/2$ and also gives $x=y$ if $z=0$. The second follows from weights $(2(x+y-1),1,1)$ for $x+y\ge1$. Otherwise $(1-x-y)^2\le1-x-y\le1-z$.

Twice the sum equals $v^\top Mv$, where $v$ starts with one and contains the fifteen distances. Every leaf has positive leading principal minors of $-M$. By Sylvester’s criterion the sum is negative. This contradicts the nonnegativity of its terms. The verifier uses integer arithmetic and checks each division for exactness.

## Polski

### Dwa certyfikaty dla dopasowania trójkątów

Suplement daje osobno skonstruowane certyfikaty obu nierówności (9) z sekcji 6 pracy
M. Grenfella [The limiting Ptolemaic gap for triangle decompositions](https://hexagonmath.org/2612.03155v1).
Model OpenAI wygenerował współczynniki od początku metodą programowania półokreślonego.
Część I pracy o grafach sześciennych korzysta z tych nierówności w sekcji 3. Dowód ostrej granicy ogólnej $11/20$ korzysta z własnych nierówności lokalnych. [Preprint o grafach sześciennych](../cubic/README.md#polski) · [Dowód granicy ogólnej w Lean](../../../FORMALIZATION.md#polski)

Uruchom weryfikator w tym katalogu z Pythonem 3 i włączonymi asercjami. Wystarcza biblioteka standardowa.

~~~sh
python3 verify_matching.py
~~~

### Sprawdzane nierówności

Niech $d$ będzie pseudometryką ptolemejską na sześciu pozycjach
spełniającą $4\sum_{i \lt j} w_i w_j d_{ij}\le(\sum_i w_i)^2$
dla wszystkich $w_i\ge0$. Punkty mogą się pokrywać.
Niech $\delta_{ijk}=9/4-d_{ij}-d_{ik}-d_{jk}$, $s=\delta_{012}\le\delta_{345}$.
Zakładamy, że $d_{03}+d_{14}+d_{25}$ jest najmniejszą sumą spośród
sześciu dopasowań pozycji $345$ do $012$. Remisy są dozwolone.
Dla każdego wiersza tabeli zachodzi

```math
\delta_{345}+a s+b(d_{13}-d_{03})+\frac{d_{02}-d_{12}}{16}>q.
```

| Kod | $a$ | $b$ | $q$ | Liczba liści |
|---|---|---|---|---|
| G | $5/2$ | $1/4$ | $7/40$ | 5 |
| M | $3/2$ | $23/100$ | $3/20$ | 6 |

### Dlaczego sprawdzenie wystarcza

Skrypt zakłada zaprzeczenie wybranej nierówności. Mnoży różnicę
prawej i lewej strony przez 400. Otrzymaną formę dodaje do nieujemnych
form afinicznych wynikających z założeń. Dla każdej gałęzi drzewa
dołącza odpowiednią nierówność $b' d_{ij}-a'\ge0$ albo
$b' d_{ij}-a'\le0$. Obie gałęzie pokrywają wszystkie możliwości.

W liściu skrypt sumuje z dodatnimi wagami iloczyny dwóch form
afinicznych, różnice stron nierówności Ptolemeusza i dwa testy
na trzech punktach. Dla $x=d_{ij}, y=d_{ik}, z=d_{jk}$ testami są
$4z\delta_{ijk}-(x-y)^2$ i $1-z-(x+y-1)^2$. Pierwszy wynika z warunku
wagowego dla $(1,1+u,1-u)$ przy $u=(x-y)/(2z)$. Mamy $|u|\le1/2$,
a dla $z=0$ zachodzi $x=y$. Drugi wynika z wag $(2(x+y-1),1,1)$
dla $x+y\ge1$. W pozostałym przypadku $(1-x-y)^2\le1-x-y\le1-z$.

Dwukrotność sumy ma postać $v^\top Mv$, gdzie $v$ zaczyna się od jedynki
i zawiera piętnaście odległości. W każdym liściu wszystkie wiodące
minory główne $-M$ są dodatnie. Według kryterium Sylvestera suma jest
ujemna. Przeczy to nieujemności jej składników. Skrypt wykonuje obliczenia
na liczbach całkowitych i sprawdza dokładność każdego dzielenia.
