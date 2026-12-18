[English (canonical)](#english) · [Polski (tłumaczenie)](#polski)

## English

### How much does a graph lose when three colours are not enough?

Przemysław Lepiarz · Version 3.0 · 18 December 2026 · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

**The smallest possible deficit is $11/20$.** Take a graph whose edges are partitioned into triangles. If its vertices cannot be properly coloured with three colours, the total perimeter of the triangles falls at least $11/20$ short of the sum of their individual maxima. One graph with four triangles attains equality. Every such graph with at least seven triangles has a strictly larger deficit. In symbols, the sharp uniform constant is $c_* = \inf_G \Delta(G) = 11/20$. [Version 3.0 results](paper/v3.0/README.md)

### Why colour a graph to study a quantum network?

The project began with OpenAI’s work on the geometry of the asymptotic spectrum of tensors. We asked an OpenAI model to look for applications to five open problems in physics, including at least two in quantum physics. The test was whether the resulting arguments would survive verification. [Starting paper](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

Imagine **15 laboratories** sharing a supply of GHZ states. Each state spans all the laboratories. They want one independent entangled pair of qubits, called a Bell pair, on each of **30 links**. When the laboratories make many copies of the network, how many GHZ states do they need per copy? In the original problem, the laboratories use stochastic local operations and classical communication. They must produce the exact state when they succeed, and any positive probability of success is allowed. [Original Petersen preprint, Section 5](paper/petersen.pdf)

The Petersen graph has ten vertices and fifteen edges. Each edge represents one laboratory. Two laboratories need a Bell pair if their edges meet. The three edges meeting at each vertex therefore give one triangle of links. The ten triangles together form the line graph of Petersen. The geometry models the price of a link as a distance. The question becomes how close all ten perimeters can get to their individual maxima at the same time. [Tomar v5](https://hexagonmath.org/2612.00226v5)

### How a colour conflict creates a deficit

Start with $t$ triangles that partition the edges, with each edge used once. Assign a distance to each pair of vertices. Distinct vertices may be at distance zero. The distances must satisfy Ptolemy’s inequality and an inequality for weighted sums of distances. Using equal weights on the three vertices of a triangle bounds its perimeter by $9/4$. The deficit $\Delta(G)$ is $9t/4$ minus the largest admissible total perimeter.

A proper three-colouring attains $9t/4$. Place the vertices on three points at mutual distance $3/4$, one point per colour. Every triangle then uses all three points. When three colours are insufficient, the new proof starts from a triangle with the smallest deficit and uses it to assign tentative colours. It locates a triangle with a colour conflict and two neighbouring triangles, one for each of the conflicting vertices. A short chain of intersecting triangles connects the reference triangle to this conflict. The proof bounds the perimeter loss along the chain and at its end. It also uses a second estimate with a term proportional to $t-11$. The cases with at most six triangles come from the earlier finite argument. [Uniform PDF in English](paper/v3.0/uniform/uniform.pdf) · [Uniform PDF in Polish](paper/v3.0/uniform/uniform-pl.pdf)

### What the other two papers measure

- **Cubic graphs.** In a cubic graph, each vertex meets three edges. Those edges form a triangle in its line graph. When the cubic graph has no proper three-edge-colouring, the smallest deficit at order $t$ tends to $3/2$. When removing two edges is the minimum needed to allow such a colouring, the first correction is $-4/t$. The paper also describes how deficits concentrate in almost optimal configurations. The exact geometric optimum for the Petersen line graph remains open. [Cubic PDF in English](paper/v3.0/cubic/CubicThreshold.pdf) · [Cubic PDF in Polish](paper/v3.0/cubic/CubicThreshold-pl.pdf)
- **Fractional packing.** An obstruction is a minimal group of triangles that cannot be three-coloured. Assign weights to these groups so that the weights of groups containing any one triangle sum to at most one. If $\nu$ is the largest total weight, then $\Delta\ge11\nu/20$. The inequality is strict when $0 \lt 6\nu \lt t$. The same graph can give $\nu=2$ or $\nu=4/3$ depending on the decomposition. The paper also gives a sharp first-order correction for connected examples when the packing weight is small compared with $t$. [Packing PDF in English](paper/v3.0/packing/packing.pdf) · [Packing PDF in Polish](paper/v3.0/packing/packing-pl.pdf)

### What transfers to tensors?

The geometric results require only the assumptions on the graph and its distances. Under (H1), (H3), (H5) and (H6) of Tomar v5, Proposition 8.4 gives $\tau\le\kappa\le\kappa_{\mathrm P}$. Here $\tau$ is the tensor exponent and $\kappa_{\mathrm P}$ is the geometric optimum used above. Both $9t/4-\kappa$ and $9t/4-\tau$ are therefore at least $11/20$ for graphs that require more than three colours, with strict inequalities for $t\ge7$. This complements the bound in Corollary 8.28, which depends on the number of edges that must be removed to allow a three-edge-colouring. The exact tensor exponent for the Petersen network remains open. [Tomar v5, Proposition 8.4 and Corollary 8.28](https://hexagonmath.org/2612.00226v5)

### How the first two releases evolved

The author set the goal, requested formal verification, reviewed parts of the work and asked for a stronger result. An OpenAI model developed the mathematical arguments, generated the checks and drafted the preprints.

| UTC in 2026 | Record |
| --- | --- |
| 12 December, 21:03:40 | [First commit](https://github.com/przemeqq/quantum-network/commit/9960c0b542ce72a45b830a5c9749763d65530420), about half an hour after the first question. |
| 12 December, 22:02:20 | [Version 1 proofs](https://github.com/przemeqq/quantum-network/commit/2c686b272331cb1ab305bff98df5694bcd5cd6cc) for Petersen and the uniform bound $5/32$. |
| 13 December, 08:46:49 | [Version 1.0 release](https://github.com/przemeqq/quantum-network/commit/70e8455fd1295a32c363d7a3528595ddbd90508e) after a review of both papers. |
| 13 December, 20:20:35 | [Version 2 proofs](https://github.com/przemeqq/quantum-network/commit/aca2ca4e71c97e500e9a80ca9b4014bca3c677c6) for the uniform bound $3/10$ and the stronger bound $11/20$ for line graphs of cubic graphs with no three-edge-colouring. |
| 13 December, 21:18:10 | [Version 2.0 release](https://github.com/przemeqq/quantum-network/commit/1e1d10b3d96d9ca880930785f76e32a44624fdf7), 24 hours and 14 minutes after the first commit. |
| 17 December, 22:28:47 | [Sharp constant](https://github.com/przemeqq/quantum-network/commit/2118f5b04c9484a63789f2bcaf58e642565cdff8) from the path and conflict inequalities. |
| 18 December, 06:52:09 | [Lean proof](https://github.com/przemeqq/quantum-network/commit/78d320098adaf397d4e5814082e609983fea89e5) of the exact minimum and strict inequality for seven or more triangles. |

Version 1 traced colours around cycles. Version 2 compared each triangle with a single reference triangle. The author estimates about four hours of human work on v1 and under eight hours across v1 and v2. The elapsed time includes the overnight break and ends before later Hexagon moderation. Both editions remain available. [Archived v2 overview in Polish](https://github.com/przemeqq/quantum-network/blob/v2.0/OMOWIENIE.md) · [Preprint index](paper/README.md) · [Version 1.0 on Zenodo](https://doi.org/10.5281/zenodo.25150237) · [Version 2.0 on Zenodo](https://doi.org/10.5281/zenodo.25166748) · [Draft history](https://github.com/przemeqq/quantum-network/tree/65f39e7ecb317e89fc4d61630448254420739795/paper)

### What we checked

The papers give the mathematical reductions and limiting arguments. Python verifies finite certificates, enumerated cases and examples with exact arithmetic. Two separate implementations of the principal uniform checks use the same certificate data. The same OpenAI model wrote both. Lean proves the sharp uniform minimum. Its kernel verifies the reduction to two explicit finite inputs. The full proof checks them by `native_decide`, which also trusts the Lean compiler and runtime. The cubic asymptotics and the packing theorems have written proofs. [Lean formalization](FORMALIZATION.md) · [Run the v3 checks](paper/v3.0/README.md#reproduce-the-checks) · [Archived v2 verification record](verification/build.txt)

## Polski

### Ile traci graf, kiedy trzy kolory nie wystarczają?

Przemysław Lepiarz · Wersja 3.0 · 18 grudnia 2026 · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

**Najmniejszy możliwy deficyt wynosi $11/20$.** Weźmy graf z podziałem krawędzi na trójkąty. Jeżeli jego wierzchołków nie da się poprawnie pokolorować trzema kolorami, suma obwodów trójkątów jest co najmniej o $11/20$ mniejsza od sumy ich indywidualnych maksimów. Jeden graf z czterema trójkątami osiąga równość. Każdy taki graf z co najmniej siedmioma trójkątami ma większy deficyt. Ostra stała ogólna wynosi więc $c_* = \inf_G \Delta(G) = 11/20$. [Wyniki wersji 3.0](paper/v3.0/README.md)

### Dlaczego kolorujemy graf, żeby badać sieć kwantową?

Punktem wyjścia była praca OpenAI o geometrii asymptotycznego spektrum tensorów. Poprosiliśmy model OpenAI o szukanie zastosowań do pięciu otwartych problemów fizyki, w tym co najmniej dwóch problemów fizyki kwantowej. Chcieliśmy sprawdzić, czy uzyskane argumenty wytrzymają weryfikację. [Praca wyjściowa](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

Wyobraźmy sobie **15 laboratoriów** ze wspólnym zapasem stanów GHZ. Każdy stan obejmuje wszystkie laboratoria. Na każdym z **30 połączeń** laboratoria chcą uzyskać niezależną parę splątanych kubitów, czyli parę Bella. Gdy przygotowują wiele kopii sieci, ile stanów GHZ potrzebują na jedną kopię? W pierwotnym problemie laboratoria używają stochastycznych operacji lokalnych i komunikacji klasycznej. W razie sukcesu mają uzyskać dokładny stan, a prawdopodobieństwo sukcesu może być dowolne, byle dodatnie. [Pierwsza praca o grafie Petersena, sekcja 5](paper/petersen.pdf)

Graf Petersena ma dziesięć wierzchołków i piętnaście krawędzi. Każda krawędź oznacza jedno laboratorium. Dwa laboratoria potrzebują pary Bella, jeśli ich krawędzie mają wspólny koniec. Trzy krawędzie przy każdym wierzchołku wyznaczają więc jeden trójkąt połączeń. Dziesięć trójkątów tworzy graf krawędziowy Petersena. Geometria przedstawia cenę połączenia jako odległość. Pytanie brzmi, jak blisko swoich maksimów mogą jednocześnie znaleźć się wszystkie dziesięć obwodów. [Tomar v5](https://hexagonmath.org/2612.00226v5)

### Jak konflikt kolorów powoduje deficyt

Weźmy $t$ trójkątów, które tworzą podział krawędzi. Każda krawędź należy do dokładnie jednego trójkąta. Przypiszmy odległość każdej parze wierzchołków. Różne wierzchołki mogą mieć odległość zero. Odległości muszą spełniać nierówność Ptolemeusza i warunek na ważoną sumę odległości. Wzięcie równych wag dla trzech wierzchołków ogranicza obwód trójkąta do $9/4$. Deficyt $\Delta(G)$ to $9t/4$ pomniejszone o największą dopuszczalną sumę obwodów.

Poprawne kolorowanie trzema kolorami pozwala osiągnąć $9t/4$. Umieszczamy wierzchołki na trzech punktach w odległości $3/4$ od siebie, po jednym punkcie na kolor. Każdy trójkąt wykorzystuje wtedy wszystkie trzy punkty. Gdy trzy kolory nie wystarczają, nowy dowód zaczyna od trójkąta o najmniejszym deficycie i używa go do wstępnego przypisania kolorów. Znajduje trójkąt z konfliktem i dwa sąsiednie trójkąty, po jednym dla każdego z dwóch wierzchołków konfliktu. Krótki ciąg przecinających się trójkątów łączy trójkąt odniesienia z konfliktem. Dowód ogranicza od dołu stratę obwodu wzdłuż ciągu i na jego końcu. Korzysta też z osobnego oszacowania ze składnikiem proporcjonalnym do $t-11$. Przypadki z co najwyżej sześcioma trójkątami pochodzą z wcześniejszego argumentu skończonego. [PDF granicy ogólnej po angielsku](paper/v3.0/uniform/uniform.pdf) · [PDF granicy ogólnej po polsku](paper/v3.0/uniform/uniform-pl.pdf)

### Co mierzą pozostałe dwie prace

- **Grafy sześcienne.** W grafie sześciennym przy każdym wierzchołku spotykają się trzy krawędzie. Tworzą trójkąt w jego grafie krawędziowym. Gdy grafu sześciennego nie da się poprawnie pokolorować trzema kolorami na krawędziach, najmniejszy deficyt przy $t$ wierzchołkach dąży do $3/2$. Jeżeli do uzyskania takiego kolorowania trzeba usunąć co najmniej dwie krawędzie i dwie wystarczają, poprawka pierwszego rzędu wynosi $-4/t$. Praca opisuje też, jak skupiają się deficyty w prawie optymalnych układach. Dokładne optimum geometryczne dla grafu krawędziowego Petersena pozostaje otwarte. [PDF o grafach sześciennych po angielsku](paper/v3.0/cubic/CubicThreshold.pdf) · [PDF o grafach sześciennych po polsku](paper/v3.0/cubic/CubicThreshold-pl.pdf)
- **Pakowanie ułamkowe.** Przeszkoda to minimalna grupa trójkątów, której nie da się pokolorować trzema kolorami. Przypisujemy wagi grupom tak, by suma wag grup zawierających dowolny trójkąt wynosiła co najwyżej jeden. Jeśli $\nu$ to największa łączna waga, to $\Delta\ge11\nu/20$. Nierówność jest ścisła dla $0 \lt 6\nu \lt t$. Ten sam graf może dać $\nu=2$ lub $\nu=4/3$ zależnie od rozkładu. Praca podaje też ostrą poprawkę pierwszego rzędu dla spójnych przykładów, gdy waga pakowania jest mała w stosunku do $t$. [PDF o pakowaniu po angielsku](paper/v3.0/packing/packing.pdf) · [PDF o pakowaniu po polsku](paper/v3.0/packing/packing-pl.pdf)

### Co przenosi się na tensory?

Wyniki geometryczne wymagają tylko założeń o grafie i odległościach. Przy założeniach (H1), (H3), (H5) i (H6) stwierdzenie 8.4 Tomara v5 daje $\tau\le\kappa\le\kappa_{\mathrm P}$. Tutaj $\tau$ to wykładnik tensorowy, a $\kappa_{\mathrm P}$ to użyte wyżej optimum geometryczne. Dla grafów wymagających więcej niż trzech kolorów zarówno $9t/4-\kappa$, jak i $9t/4-\tau$ wynoszą więc co najmniej $11/20$. Dla $t\ge7$ obie nierówności są ścisłe. Wynik uzupełnia oszacowanie z wniosku 8.28, które zależy od liczby krawędzi, jakie trzeba usunąć, aby poprawnie pokolorować krawędzie trzema kolorami. Dokładny wykładnik tensorowy dla sieci Petersena pozostaje otwarty. [Tomar v5, stwierdzenie 8.4 i wniosek 8.28](https://hexagonmath.org/2612.00226v5)

### Jak powstały pierwsze dwa wydania

Autor wyznaczył cel, poprosił o weryfikację formalną, przejrzał część pracy i poprosił o mocniejszy wynik. Model OpenAI opracował argumenty matematyczne, przygotował testy i napisał szkice preprintów.

| Czas UTC w 2026 roku | Zapis w repozytorium |
| --- | --- |
| 12 grudnia, 21:03:40 | [Pierwszy commit](https://github.com/przemeqq/quantum-network/commit/9960c0b542ce72a45b830a5c9749763d65530420), około pół godziny po pierwszym pytaniu. |
| 12 grudnia, 22:02:20 | [Dowody v1](https://github.com/przemeqq/quantum-network/commit/2c686b272331cb1ab305bff98df5694bcd5cd6cc) dla Petersena i ogólnej granicy $5/32$. |
| 13 grudnia, 08:46:49 | [Wydanie v1.0](https://github.com/przemeqq/quantum-network/commit/70e8455fd1295a32c363d7a3528595ddbd90508e) po przeglądzie obu prac. |
| 13 grudnia, 20:20:35 | [Dowody v2](https://github.com/przemeqq/quantum-network/commit/aca2ca4e71c97e500e9a80ca9b4014bca3c677c6) dla granicy ogólnej $3/10$ i mocniejszej granicy $11/20$ dla grafów krawędziowych grafów sześciennych bez poprawnego kolorowania krawędzi trzema kolorami. |
| 13 grudnia, 21:18:10 | [Wydanie v2.0](https://github.com/przemeqq/quantum-network/commit/1e1d10b3d96d9ca880930785f76e32a44624fdf7), 24 godziny i 14 minut po pierwszym commicie. |
| 17 grudnia, 22:28:47 | [Ostra stała](https://github.com/przemeqq/quantum-network/commit/2118f5b04c9484a63789f2bcaf58e642565cdff8) z nierówności dla ścieżki i konfliktu. |
| 18 grudnia, 06:52:09 | [Dowód w Lean](https://github.com/przemeqq/quantum-network/commit/78d320098adaf397d4e5814082e609983fea89e5) dokładnego minimum i ścisłej nierówności dla co najmniej siedmiu trójkątów. |

W v1 śledziliśmy kolory wzdłuż cykli. W v2 porównaliśmy każdy trójkąt z jednym trójkątem odniesienia. Autor szacuje swój czas na około cztery godziny dla v1 i łącznie mniej niż osiem godzin dla v1 i v2. Czas od pierwszego commitu do wydania obejmuje nocną przerwę. Kończy się przed późniejszą moderacją na Hexagonie. Oba wydania pozostają dostępne. [Archiwalne omówienie v2 po polsku](https://github.com/przemeqq/quantum-network/blob/v2.0/OMOWIENIE.md) · [Indeks preprintów](paper/README.md) · [Wersja 1.0 w Zenodo](https://doi.org/10.5281/zenodo.25150237) · [Wersja 2.0 w Zenodo](https://doi.org/10.5281/zenodo.25166748) · [Historia szkiców](https://github.com/przemeqq/quantum-network/tree/65f39e7ecb317e89fc4d61630448254420739795/paper)

### Co zweryfikowaliśmy

Preprinty zawierają redukcje matematyczne i przejścia graniczne. Python sprawdza certyfikaty skończone, enumeracje i przykłady w arytmetyce dokładnej. Dwie osobne implementacje głównych testów granicy ogólnej używają tych samych danych certyfikatów. Obie napisał ten sam model OpenAI. Lean dowodzi optymalności stałej ogólnej. Jądro weryfikuje redukcję do dwóch jawnych przesłanek skończonych. Pełny dowód sprawdza je przez `native_decide`, co wymaga zaufania także do kompilatora i środowiska wykonawczego Lean. Asymptotyka dla grafów sześciennych i twierdzenia o pakowaniu mają dowody pisemne. [Formalizacja w Lean](FORMALIZATION.md) · [Uruchomienie testów v3](paper/v3.0/README.md#odtworzenie-kontroli) · [Archiwalny zapis weryfikacji v2](verification/build.txt)
