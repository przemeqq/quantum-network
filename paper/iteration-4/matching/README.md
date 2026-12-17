# Dwa certyfikaty dla dopasowania trójkątów

Suplement daje niezależne certyfikaty obu nierówności (9) z sekcji 6 pracy
M. Grenfella [The limiting Ptolemaic gap for triangle decompositions](https://hexagonmath.org/2612.03155v1).
Model OpenAI wygenerował współczynniki od początku metodą programowania półokreślonego.
Do sprawdzenia wystarczą pliki z tego katalogu i biblioteka standardowa Pythona 3.

~~~sh
python3 verify_matching.py
~~~

## Sprawdzane nierówności

Niech $d$ będzie pseudometryką ptolemejską na sześciu pozycjach
spełniającą $4\sum_{i<j} w_i w_j d_{ij}\le(\sum_i w_i)^2$
dla wszystkich $w_i\ge0$. Punkty mogą się pokrywać.
Niech $\delta_{ijk}=9/4-d_{ij}-d_{ik}-d_{jk}$, $s=\delta_{012}\le\delta_{345}$.
Zakładamy, że $d_{03}+d_{14}+d_{25}$ jest najmniejszą sumą spośród
sześciu dopasowań pozycji $345$ do $012$. Remisy są dozwolone.
Dla każdego wiersza tabeli zachodzi

$$
\delta_{345}+a s+b(d_{13}-d_{03})+\frac{d_{02}-d_{12}}{16}>q.
$$

| Kod | $a$ | $b$ | $q$ | Liczba liści |
|---|---|---|---|---|
| G | $5/2$ | $1/4$ | $7/40$ | 5 |
| M | $3/2$ | $23/100$ | $3/20$ | 6 |

## Dlaczego sprawdzenie wystarcza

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
