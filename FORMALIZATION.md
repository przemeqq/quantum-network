[English (canonical)](#english) · [Polski (tłumaczenie)](#polski)

## English

### What Lean proves

[Checked statements and axiom reports](verification/sharp-axioms.txt)

The [uniform preprint](paper/v3.0/uniform/uniform.pdf) treats a finite simple graph by listing its triangles. [TrianglePartition](QuantumNetwork/Uniform.lean) requires three distinct vertices in each triangle and at most one common vertex in any two triangles. Each edge occurs exactly once. `ThreeColourable` asks for one colouring of all vertices that is injective on each triangle. [Admissible](QuantumNetwork/Mass.lean) quantifies over all nonnegative real weights. Its sum uses ordered pairs, so the factor 2 there gives the factor 4 in the paper. [partitionKappa](QuantumNetwork/Gap.lean) is the supremum of the edge sum.

[SharpConclusion](QuantumNetwork/SharpConclusion.lean) gives two ways to state the answer. `QuantumNetwork.Sharp.sharp_minimum` proves that $11/20$ is a least element of the set of deficits. `cStar` gives its infimum. The four-triangle witness is part of the proof. `checked_gap` proves the lower bound for every such partition with no proper three-colouring, strictly for $t\ge7$.

**Trust boundary.** These three theorems have two explicit finite inputs. [AuditSharp](scripts/AuditSharp.lean) reports dependencies of 46 declarations. The audit allows only `propext`, `Classical.choice` and `Quot.sound`. The two inputs contain no free graph or metric.

| Input | Meaning | Verification |
| --- | --- | --- |
| [Certified](QuantumNetwork/SharpSuite.lean) | There are trees and matrices accepted for all 17 fixed systems. | [replay](QuantumNetwork/SharpData.lean) reconstructs the witnesses from the certificate stream. |
| [scanPass = true](QuantumNetwork/SharpGrade.lean) | The six-row search succeeds. | Each accepted family supplies a colouring, a four-clique or a checked placement of a template. |

[SharpCompiled](scripts/SharpCompiled.lean) uses `native_decide` for exactly these two computations. This step trusts Lean's compiler and runtime. [SharpResult](scripts/SharpResult.lean) combines the proofs. In namespace `QuantumNetwork.Sharp.Compiled`, `exactMinimum`, `exactConstant`, `uniform` and `refinement` have no certificate or enumeration hypotheses. A separate audit of the six final statements also allows `Lean.ofReduceBool` and `Lean.trustCompiler`.

### How the parts fit

1. **Small families.** [The encoding](QuantumNetwork/SharpEncoding.lean) assigns each shared vertex a six-bit incidence mask. [The scan](QuantumNetwork/SharpScan.lean) covers every admissible list. [Colour and clique tests](QuantumNetwork/SharpColour.lean) and [template placements](QuantumNetwork/SharpEmbed.lean) have soundness proofs. [small_of_scan](QuantumNetwork/SharpClassification.lean) applies them to the original family. The template lookup only proposes a match. [checkPlacement](QuantumNetwork/SharpPlacementCheck.lean) verifies it on the original rows. [small_template_bounds](QuantumNetwork/SharpSmallLink.lean) combines `small0` through `small4`. Generated checkpoints in `Small1`–`Small4` are polynomial data. Lean checks the identities with `decide +kernel`. [clique_bound](QuantumNetwork/SharpClique.lean) handles every four-clique.
2. **Local inequalities.** [Case reduction](QuantumNetwork/SharpCases.lean) treats relabelling, ties and the choices of nearest point. [The bridge](QuantumNetwork/SharpBridge.lean) connects the actual [polynomial lists](QuantumNetwork/SharpRoots.lean) to 9 endpoint, 4 path and 4 appendix cases. [CertificateTree.check_excludes](QuantumNetwork/SharpTree.lean) covers both signs at each split. The verifier checks the [polynomial expansion](QuantumNetwork/SharpExpansion.lean) and [positive definiteness](QuantumNetwork/SharpMatrix.lean) by Schur complements with exact integer division. The 16 coordinates are the constant and the 15 pair distances. The 2,780 + 23 + 136 leaves come from [revision 2118f5b04c9484a63789f2bcaf58e642565cdff8](https://github.com/przemeqq/quantum-network/commit/2118f5b04c9484a63789f2bcaf58e642565cdff8).
3. **Global argument.** The paper uses Menger's theorem. Lean [glues colourings and proves a boundary bound](QuantumNetwork/SharpCut.lean). [path_cost](QuantumNetwork/SharpLayers.lean) counts distance layers and accumulates the transport inequalities. [pointwise](QuantumNetwork/Sharp.lean) handles minimal subfamilies and the zero minimum loss case. [Attainment](QuantumNetwork/Attainment.lean) allows the strict bound to pass to the optimum. No local estimate from Grenfell is a premise.
4. **Scope.** `tensor` and `tensorStrict` assume $\tau\le\kappa_{\rm P}$. The comparison under (H1), (H3), (H5) and (H6) is external, from [Tomar v5, Proposition 8.4](https://hexagonmath.org/pdf/2612.00226v5#page=24). The cubic asymptotics, fractional packing and optional supplement retain their written proofs and accompanying computations. They are outside the formal proof of the minimum.

### Continuous integration

The [v3 workflow](.github/workflows/review-v3.yml) runs on pushes, pull requests and manual dispatches. Its `certificates` job runs the Python suite. The separate `sharp-lean` job runs [verify_sharp.py](scripts/verify_sharp.py) on Ubuntu with a 150-minute limit. [lean.yml](.github/workflows/lean.yml) retains the earlier proof suite. The checked-in report comes from the local Windows build. [Run 50243632814](https://github.com/przemeqq/quantum-network/actions/runs/50243632814) checks the [same Lean sources at 78d3200](https://github.com/przemeqq/quantum-network/tree/78d320098adaf397d4e5814082e609983fea89e5/QuantumNetwork) on Ubuntu. [Open the sharp-lean job](https://github.com/przemeqq/quantum-network/actions/runs/50243632814/job/154961894725).

### Reproduce

Use Python 3.10+ without `-O`, the [pinned Lean 4.24.0](lean-toolchain) and Mathlib. From the repository root, run

~~~sh
lake exe cache get
python -B paper/v3.0/check.py
python -B scripts/verify_sharp.py
~~~

The first Python command needs only the standard library. The second runs the Lean builds, dependency audit, finite checks and final theorems. Allow time for the five template proofs on a clean build. [CheckSmall](scripts/CheckSmall.lean) also reports a breakdown of the 89,105 labelled families. It finds 63,425 colourable, 21,240 with a four-clique, 3,060 remaining nonminimal families and 180 + 1,200 minimal families on five and six triangles. The proof checks a template even on the 3,060 nonminimal cases.

For an optional kernel check of all 2,939 matrices extracted by Python, use a fresh output path and run

~~~sh
python -B scripts/sharp_matrices.py matrices.tsv --kernel --jobs 2
~~~

This checks the numerical matrices alone. The tree replay additionally checks their relation to each polynomial and every branch. The two Python verifiers use separate code and the same certificate files. The same OpenAI model produced both. A human checked and understood part of the work.

## Polski

### Co dowodzi Lean

[Sprawdzone twierdzenia i raporty o aksjomatach](verification/sharp-axioms.txt)

[Praca ogólna](paper/v3.0/uniform/uniform-pl.pdf) opisuje skończony graf prosty przez listę trójkątów. [TrianglePartition](QuantumNetwork/Uniform.lean) wymaga trzech różnych wierzchołków w każdym trójkącie i najwyżej jednego wspólnego wierzchołka dla każdej pary trójkątów. Każda krawędź występuje dokładnie raz. `ThreeColourable` wymaga jednego kolorowania wszystkich wierzchołków, które daje trzy różne kolory na każdym trójkącie. [Admissible](QuantumNetwork/Mass.lean) uwzględnia wszystkie nieujemne wagi rzeczywiste. Suma biegnie po parach uporządkowanych, więc czynnik 2 odpowiada czynnikowi 4 w pracy. [partitionKappa](QuantumNetwork/Gap.lean) oznacza supremum sumy długości krawędzi.

W [SharpConclusion](QuantumNetwork/SharpConclusion.lean) twierdzenie `QuantumNetwork.Sharp.sharp_minimum` dowodzi, że $11/20$ jest najmniejszym elementem zbioru deficytów. Twierdzenie `cStar` podaje jego infimum. Dowód zawiera przykład z czterema trójkątami. Twierdzenie `checked_gap` daje dolną granicę dla każdego takiego podziału bez poprawnego kolorowania trzema kolorami i ścisłą nierówność dla $t\ge7$.

**Zakres zaufania.** Te trzy twierdzenia mają dwie jawne przesłanki skończone. [AuditSharp](scripts/AuditSharp.lean) podaje zależności 46 deklaracji. Audyt dopuszcza tylko `propext`, `Classical.choice` i `Quot.sound`. Obie przesłanki są niezależne od grafu i metryki.

| Przesłanka | Znaczenie | Sprawdzenie |
| --- | --- | --- |
| [Certified](QuantumNetwork/SharpSuite.lean) | Dla wszystkich 17 ustalonych układów istnieją drzewa i macierze, które przechodzą test. | [replay](QuantumNetwork/SharpData.lean) odtwarza je z danych certyfikatów. |
| [scanPass = true](QuantumNetwork/SharpGrade.lean) | Przegląd układów o sześciu wierszach kończy się powodzeniem. | Dla każdej rodziny test potwierdza kolorowanie, czteroklikę lub osadzenie wzorca. |

[SharpCompiled](scripts/SharpCompiled.lean) używa `native_decide` dokładnie do tych dwóch obliczeń. Ten krok wymaga zaufania do kompilatora i środowiska wykonawczego Lean. [SharpResult](scripts/SharpResult.lean) łączy dowody. W przestrzeni nazw `QuantumNetwork.Sharp.Compiled` twierdzenia `exactMinimum`, `exactConstant`, `uniform` i `refinement` nie mają już założeń o certyfikatach ani przeglądzie. Osobny audyt sześciu końcowych twierdzeń dopuszcza dodatkowo `Lean.ofReduceBool` i `Lean.trustCompiler`.

### Jak łączą się części dowodu

1. **Małe rodziny.** [Kodowanie](QuantumNetwork/SharpEncoding.lean) przypisuje każdemu wspólnemu wierzchołkowi sześć bitów, po jednym na trójkąt. [Przegląd](QuantumNetwork/SharpScan.lean) obejmuje wszystkie dopuszczalne listy. Lean dowodzi poprawności [testów kolorowania i kliki](QuantumNetwork/SharpColour.lean) oraz [osadzania wzorców](QuantumNetwork/SharpEmbed.lean). [small_of_scan](QuantumNetwork/SharpClassification.lean) stosuje je do rodziny wyjściowej. Tablica podpowiada wzorzec, a [checkPlacement](QuantumNetwork/SharpPlacementCheck.lean) sprawdza jego osadzenie na wyjściowych wierszach. [small_template_bounds](QuantumNetwork/SharpSmallLink.lean) łączy dowody od `small0` do `small4`. Wygenerowane wartości pośrednie w `Small1`–`Small4` są danymi wielomianowymi. Lean sprawdza tożsamości przez `decide +kernel`. [clique_bound](QuantumNetwork/SharpClique.lean) obejmuje każdą czteroklikę.
2. **Lokalne nierówności.** [Podział na przypadki](QuantumNetwork/SharpCases.lean) uwzględnia zamiany etykiet, remisy i wybór najbliższego punktu. [SharpBridge](QuantumNetwork/SharpBridge.lean) łączy konkretne [listy wielomianów](QuantumNetwork/SharpRoots.lean) z 9 przypadkami końca ścieżki, 4 przypadkami jej kosztu i 4 z dodatku. [CertificateTree.check_excludes](QuantumNetwork/SharpTree.lean) obejmuje oba znaki w każdym rozgałęzieniu. Weryfikator sprawdza [rozwinięcie wielomianu](QuantumNetwork/SharpExpansion.lean) i [dodatnią określoność](QuantumNetwork/SharpMatrix.lean) przez dopełnienia Schura z dokładnym dzieleniem całkowitym. Na 16 współrzędnych składają się stała i 15 odległości między parami. Wszystkie 2780 + 23 + 136 liści pochodzą z [rewizji 2118f5b04c9484a63789f2bcaf58e642565cdff8](https://github.com/przemeqq/quantum-network/commit/2118f5b04c9484a63789f2bcaf58e642565cdff8).
3. **Dowód ogólny.** W pracy stosujemy twierdzenie Mengera. W Lean [uzgadniamy kolorowania i szacujemy liczność brzegu](QuantumNetwork/SharpCut.lean). [path_cost](QuantumNetwork/SharpLayers.lean) zlicza warstwy odległości i sumuje nierówności wzdłuż ścieżki. [pointwise](QuantumNetwork/Sharp.lean) obejmuje przejście do minimalnej podrodziny i przypadek zerowego najmniejszego deficytu. [Osiąganie ekstremum](QuantumNetwork/Attainment.lean) pozwala przenieść ścisłą nierówność na optimum. Dowód nie zakłada lokalnych oszacowań Grenfella.
4. **Zakres.** Twierdzenia `tensor` i `tensorStrict` zakładają $\tau\le\kappa_{\rm P}$. Porównanie przy (H1), (H3), (H5) i (H6) pochodzi z [Propozycji 8.4 Tomara, v5](https://hexagonmath.org/pdf/2612.00226v5#page=24). Asymptotyka dla grafów sześciennych, pakowanie ułamkowe i suplement mają dowody w tekstach oraz osobne obliczenia. Pozostają poza formalnym dowodem minimum.

### Ciągła integracja

[Workflow v3](.github/workflows/review-v3.yml) działa po wysłaniu zmian, przy pull requestach i po ręcznym uruchomieniu. Zadanie `certificates` uruchamia zestaw testów w Pythonie. Osobne zadanie `sharp-lean` uruchamia [verify_sharp.py](scripts/verify_sharp.py) w Ubuntu z limitem 150 minut. [lean.yml](.github/workflows/lean.yml) nadal sprawdza wcześniejsze dowody. Raport zapisany w repozytorium pochodzi z lokalnej kompilacji w Windows. [Przebieg 50243632814](https://github.com/przemeqq/quantum-network/actions/runs/50243632814) sprawdza [ten sam kod Lean w rewizji 78d3200](https://github.com/przemeqq/quantum-network/tree/78d320098adaf397d4e5814082e609983fea89e5/QuantumNetwork) w Ubuntu. [Zadanie sharp-lean](https://github.com/przemeqq/quantum-network/actions/runs/50243632814/job/154961894725).

### Jak powtórzyć weryfikację

Użyj Pythona 3.10 lub nowszego bez opcji `-O`, [Lean 4.24.0](lean-toolchain) i Mathlib. W katalogu głównym repozytorium uruchom

~~~sh
lake exe cache get
python -B paper/v3.0/check.py
python -B scripts/verify_sharp.py
~~~

Pierwsze polecenie w Pythonie wymaga tylko biblioteki standardowej. Drugie buduje moduły Lean, sprawdza zależności, wykonuje obliczenia i weryfikuje końcowe twierdzenia. Przy pierwszym uruchomieniu najwięcej czasu zajmują dowody dla małych wzorców i sprawdzenie drzew. [CheckSmall](scripts/CheckSmall.lean) podaje też podział 89 105 rodzin etykietowanych. Wśród nich 63 425 dopuszcza trzy kolory, a 21 240 zawiera czteroklikę. Z pozostałych 3060 nie jest minimalnych. Minimalne rodziny obejmują 180 układów o pięciu trójkątach i 1200 o sześciu. Dowód sprawdza osadzenie wzorca również dla 3060 rodzin nieminimalnych.

Dodatkowo można zlecić jądru Lean sprawdzenie wszystkich 2939 macierzy wyodrębnionych przez Pythona. Wybierz nową ścieżkę wyjściową i uruchom

~~~sh
python -B scripts/sharp_matrices.py matrices.tsv --kernel --jobs 2
~~~

To polecenie sprawdza same macierze. Weryfikacja drzew obejmuje także ich związek z wielomianami i każde rozgałęzienie. Oba weryfikatory w Pythonie mają osobny kod i korzystają z tych samych plików certyfikatów. Przygotował je ten sam model OpenAI. Człowiek sprawdził i zrozumiał część pracy.
