# The sharp Ptolemaic gap for triangle decompositions

[English (canonical)](#english) · [Polski (tłumaczenie)](#polski) · [Papers and earlier editions](paper/README.md) · [Verification](FORMALIZATION.md)

## English

**Version 3.0 · Przemysław Lepiarz · December 2026** · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

The smallest Ptolemaic deficit of a finite simple graph whose edges partition into triangles and whose chromatic number exceeds three is

$$c_*=\inf_G\Delta(G)=\frac{11}{20}.$$

A graph with four triangles attains the minimum. Every such graph with $t\ge7$ triangles has $\Delta(G)>11/20$. The new step tracks the cost of a path from a triangle with least deficit to a colour conflict. This covers the previously unresolved sizes 7 through 10 without restricting the range of cross-distances.

| Version 3.0 | Main result | English | Polski |
| --- | --- | --- | --- |
| Uniform gap | Sharp constant $11/20$ | [PDF](paper/v3.0/uniform/uniform.pdf) · [TeX](paper/v3.0/uniform/uniform.tex) · [Hexagon](https://hexagonmath.org/2612.01641v3) | [PDF](paper/v3.0/uniform/uniform-pl.pdf) · [TeX](paper/v3.0/uniform/uniform-pl.tex) |
| Cubic line graphs, Parts I and II | Limit $3/2$, correction $-4/t$ at resistance two | [PDF](paper/v3.0/cubic/CubicThreshold.pdf) · [TeX](paper/v3.0/cubic/CubicThreshold.tex) · [Hexagon](https://hexagonmath.org/2612.02049v2) | [PDF](paper/v3.0/cubic/CubicThreshold-pl.pdf) · [TeX](paper/v3.0/cubic/CubicThreshold-pl.tex) |
| Fractional packing | $\Delta\ge 11\nu/20$, strict for $0<6\nu<t$ | [PDF](paper/v3.0/packing/packing.pdf) · [TeX](paper/v3.0/packing/packing.tex) · [Hexagon](https://hexagonmath.org/2612.03802v1) | [PDF](paper/v3.0/packing/packing-pl.pdf) · [TeX](paper/v3.0/packing/packing-pl.tex) |
| Uniform supplement | Four and five metric points, limits of earlier methods | [PDF](paper/v3.0/uniform/supplement.pdf) · [TeX](paper/v3.0/uniform/supplement.tex) | [PDF](paper/v3.0/uniform/supplement-pl.pdf) · [TeX](paper/v3.0/uniform/supplement-pl.tex) |

The English texts, including the supplement, are authoritative. Polish translations follow them. In the packing paper, $\nu$ refers to a fixed triangle decomposition. Theorem 1 gives the sharp finite bound. A ten-triangle example gives $\nu=2$ and $\nu=4/3$ for different decompositions of the same graph.

[How the quantum-network question led here](OMOWIENIE.md) · [Theorems and reproduction guide](paper/v3.0/README.md) · [Proof dependencies](FORMALIZATION.md)

### What the constant measures

For a pseudometric $d$ on the vertices, require Ptolemy's inequality and the mass bound

$$d_{ij}d_{k\ell}\le d_{ik}d_{j\ell}+d_{i\ell}d_{jk},\qquad 4\sum_{i<j} w_i w_j d_{ij}\le\left(\sum_i w_i\right)^2\quad(w_i\ge0).$$

Write $\kappa_{\rm P}(G)$ for the largest edge sum. Each triangle has perimeter at most $9/4$, so $\Delta(G)=9t/4-\kappa_{\rm P}(G)$. The geometric bound uses no tensor hypotheses. Under (H1), (H3), (H5) and (H6) of [Tomar v5, Proposition 8.4](https://hexagonmath.org/pdf/2612.00226v5#page=24), $\tau(G)\le\kappa_{\rm P}(G)$ gives the same lower bound for $9t/4-\tau(G)$. The example certifies sharpness for the geometric problem.

### How to check the results

Run from the repository root with Python 3.10+ and the pinned Lean 4.24.0 toolchain. The first command needs only the Python standard library.

~~~sh
python -B paper/v3.0/check.py
python -B scripts/verify_sharp.py
~~~

The [v3 workflow](.github/workflows/review-v3.yml) runs both commands in separate jobs. [Run 50243632814](https://github.com/przemeqq/quantum-network/actions/runs/50243632814) checks the Lean proof at `78d3200`. The [Lean audit](verification/sharp-axioms.txt) records the exact statements and their dependencies. The [formalization guide](FORMALIZATION.md) separates kernel proofs, executable checks and the written arguments. Lean proves the minimum in two stages. The first exposes two finite premises. The final proof uses `native_decide` to verify both and thus relies on the Lean compiler and runtime. The supplement is optional for the main theorem. The exact unrestricted minima for each size from 7 to 10 and the Petersen optimum remain open.

An OpenAI model developed the arguments, generated the certificates, wrote the code and drafted the papers. A human checked and understood some parts. The two Python implementations have the same model author and separate verification code.

### Earlier versions and citation

Przemysław Lepiarz (2026). *Ptolemaic bounds for graphs with a triangle decomposition*. Version 3.0. Zenodo. [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984) · [GitHub v3.0](https://github.com/przemeqq/quantum-network/tree/v3.0)

[Version 2.0](https://doi.org/10.5281/zenodo.25166748) proved $3/10$ in general and $11/20$ in special cases. [Version 1.0](https://doi.org/10.5281/zenodo.25150237) proved $5/32$. The [archive](paper/README.md) preserves the original files and Hexagon identifiers. The [v2 verification record](verification/build.txt) applies to that edition.

## Polski

**Wersja 3.0 · Przemysław Lepiarz · grudzień 2026** · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

Najmniejszy deficyt ptolemejski skończonego grafu prostego, którego krawędzie można podzielić na trójkąty i którego nie da się poprawnie pokolorować trzema kolorami, wynosi

$$c_*=\inf_G\Delta(G)=\frac{11}{20}.$$

Minimum osiąga graf z czterema trójkątami. Dla każdego takiego grafu z $t\ge7$ trójkątami mamy $\Delta(G)>11/20$. W nowym dowodzie śledzimy koszt ścieżki od trójkąta o najmniejszym deficycie do konfliktu kolorów. To rozstrzyga przypadki od 7 do 10 trójkątów bez ograniczania rozstępu odległości poprzecznych.

| Wersja 3.0 | Główny wynik | English | Polski |
| --- | --- | --- | --- |
| Granica ogólna | Optymalna stała $11/20$ | [PDF](paper/v3.0/uniform/uniform.pdf) · [TeX](paper/v3.0/uniform/uniform.tex) · [Hexagon](https://hexagonmath.org/2612.01641v3) | [PDF](paper/v3.0/uniform/uniform-pl.pdf) · [TeX](paper/v3.0/uniform/uniform-pl.tex) |
| Grafy krawędziowe grafów sześciennych, części I i II | Granica $3/2$, poprawka $-4/t$ dla oporu dwa | [PDF](paper/v3.0/cubic/CubicThreshold.pdf) · [TeX](paper/v3.0/cubic/CubicThreshold.tex) · [Hexagon](https://hexagonmath.org/2612.02049v2) | [PDF](paper/v3.0/cubic/CubicThreshold-pl.pdf) · [TeX](paper/v3.0/cubic/CubicThreshold-pl.tex) |
| Pakowanie ułamkowe | $\Delta\ge 11\nu/20$, a dla $0<6\nu<t$ zachodzi nierówność ścisła | [PDF](paper/v3.0/packing/packing.pdf) · [TeX](paper/v3.0/packing/packing.tex) · [Hexagon](https://hexagonmath.org/2612.03802v1) | [PDF](paper/v3.0/packing/packing-pl.pdf) · [TeX](paper/v3.0/packing/packing-pl.tex) |
| Suplement do pracy ogólnej | Cztery i pięć punktów, ograniczenia wcześniejszych metod | [PDF](paper/v3.0/uniform/supplement.pdf) · [TeX](paper/v3.0/uniform/supplement.tex) | [PDF](paper/v3.0/uniform/supplement-pl.pdf) · [TeX](paper/v3.0/uniform/supplement-pl.tex) |

W razie rozbieżności rozstrzyga angielski tekst prac i suplementu. W pracy o pakowaniu $\nu$ dotyczy ustalonego podziału na trójkąty. Twierdzenie 1 podaje optymalną granicę dla skończonych grafów. W przykładzie z dziesięcioma trójkątami dwa podziały tego samego grafu dają $\nu=2$ i $\nu=4/3$.

[Od sieci kwantowej do pytania o grafy](OMOWIENIE.md#polski) · [Twierdzenia i instrukcja sprawdzenia](paper/v3.0/README.md#polski) · [Zależności dowodu](FORMALIZATION.md#polski)

### Co mierzy stała

Na wierzchołkach grafu rozważamy pseudometryki $d$ spełniające nierówność Ptolemeusza i ograniczenie masy

$$d_{ij}d_{k\ell}\le d_{ik}d_{j\ell}+d_{i\ell}d_{jk},\qquad 4\sum_{i<j} w_i w_j d_{ij}\le\left(\sum_i w_i\right)^2\quad(w_i\ge0).$$

Niech $\kappa_{\rm P}(G)$ oznacza największą sumę długości krawędzi. Obwód każdego trójkąta wynosi co najwyżej $9/4$. Deficyt to $\Delta(G)=9t/4-\kappa_{\rm P}(G)$. Wynik geometryczny nie wymaga hipotez tensorowych. Przy założeniach (H1), (H3), (H5) i (H6) z [Propozycji 8.4 Tomara, v5](https://hexagonmath.org/pdf/2612.00226v5#page=24) mamy $\tau(G)\le\kappa_{\rm P}(G)$. Stąd ta sama dolna granica obowiązuje dla $9t/4-\tau(G)$. Przykład potwierdza optymalność stałej w zadaniu geometrycznym.

### Jak sprawdzić wyniki

Uruchom polecenia z katalogu głównego repozytorium. Użyj Pythona 3.10 lub nowszego i wersji Lean 4.24.0 wskazanej w projekcie. Pierwsze polecenie wymaga tylko biblioteki standardowej Pythona.

~~~sh
python -B paper/v3.0/check.py
python -B scripts/verify_sharp.py
~~~

[Workflow v3](.github/workflows/review-v3.yml) uruchamia oba polecenia w osobnych zadaniach. [Przebieg 50243632814](https://github.com/przemeqq/quantum-network/actions/runs/50243632814) sprawdza dowód Lean z rewizji `78d3200`. [Raport Lean](verification/sharp-axioms.txt) podaje dokładne tezy i ich zależności. [Opis formalizacji](FORMALIZATION.md#polski) rozdziela dowody sprawdzone przez jądro Lean, testy wykonywane przez programy i argumenty z prac. Dowód minimum w Lean ma dwa etapy. Pierwszy wskazuje dwie jawne przesłanki skończone. Drugi sprawdza obie przez `native_decide`, co wymaga zaufania do kompilatora i środowiska wykonawczego Lean. Suplement można pominąć przy sprawdzaniu głównego twierdzenia. Dokładne minima dla każdego rozmiaru od 7 do 10 przy dowolnej liczbie punktów oraz optimum dla grafu Petersena pozostają otwarte.

Model OpenAI opracował argumenty, wygenerował certyfikaty, napisał kod i przygotował teksty prac. Człowiek sprawdził i zrozumiał część materiału. Obie implementacje w Pythonie pochodzą od tego samego modelu. Mają osobny kod weryfikujący.

### Historia i cytowanie

Przemysław Lepiarz (2026). *Ptolemaic bounds for graphs with a triangle decomposition*. Wersja 3.0. Zenodo. [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984) · [GitHub v3.0](https://github.com/przemeqq/quantum-network/tree/v3.0)

[Wersja 2.0](https://doi.org/10.5281/zenodo.25166748) dała $3/10$ w ogólności i $11/20$ w przypadkach szczególnych. [Wersja 1.0](https://doi.org/10.5281/zenodo.25150237) dała $5/32$. [Archiwum](paper/README.md#polski) zawiera oryginalne pliki i identyfikatory Hexagon. [Protokół weryfikacji v2](verification/build.txt) dotyczy tamtego wydania.

© 2026 Przemysław Lepiarz · [Apache 2.0](LICENSES/Apache-2.0.txt) — code and formal proofs / kod i dowody formalne · [CC BY 4.0](LICENSES/CC-BY-4.0.txt) — papers and documentation / prace i dokumentacja · [License / Licencja](LICENSE)
