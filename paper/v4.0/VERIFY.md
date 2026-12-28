# Verification · Weryfikacja

[English](#english) · [Polski](#polski) · [Manuscripts / Artykuły](README.md)

## English

The [runner](check.py) requires Python 3.10 or later and its standard library. Run from the repository root with assertions enabled. No optimiser is needed to replay the certificates.

### Paper II alone

~~~sh
python -B paper/v4.0/check.py --paper-ii
python -B paper/v4.0/check.py --paper-ii --independent
~~~

The first command runs seven primary programs. The second runs the separate diameter and mixed checks. Paper II contains the entire mathematical reduction. The commands use the data and code in this repository. For the analytic route in §4 the polynomial identities in §3 are optional. Both routes use the fixed-diameter certificates, including 058, 065 and 066.

### Both papers

~~~sh
python -B paper/v4.0/check.py --files-only
python -B paper/v4.0/check.py
python -B paper/v4.0/check.py --independent
~~~

All three commands validate [96 input hashes](inputs.sha256) for 67 primary programs, five Lean files and 24 data files. The first stops there. The second runs the primary programs. The third runs 11 second implementations. The [CI workflow](../../.github/workflows/review-v4.yml) runs both suites and Lean in separate jobs.

The second suite checks all 24 external data files and selected additional inequalities. It uses the published witnesses, row conventions and mathematical reductions. For 058 and 065 it reads literal tables from the primary source. The two suites have different checking code. Both were written by OpenAI models. The second suite does not duplicate every scalar or example test in the first. Independent review of the reductions and of the link between the inequalities and the code remains necessary.

| Second implementation and scope | Data or primary program | Main check |
|---|---|---|
| [diameter](independent/diameter.md) · [Python](independent/diameter.py) | 051, 054, 058, 065, 066, 067 | Diameter ranges, 19 short-cycle trees, even constructions |
| [mixed](independent/mixed.md) · [Python](independent/mixed.py) | 072 | 216 identities with 14,796 terms by interpolation at 72 points |
| [long](independent/long.md) · [Python](independent/long.py) | 014, 016–018, 047, 049 | Rims, paths and transfer estimates |
| [short](independent/short.md) · [Python](independent/short.py) | 049 | One-edge paths in 600 intervals for heptagons |
| [rims](independent/rims.md) · [Python](independent/rims.py) | 023, 035, 040 | Weight table, 9,981 rim boxes and 16,748 path boxes |
| [blocks](independent/blocks.md) · [Python](independent/blocks.py) | 027, 034, 037, 039, 041 | 482 trees for blocking configurations |
| [trees](independent/trees.md) · [Python](independent/trees.py) | 031, 043 | Nine cycles with 150 leaves in 8 trees in 031 and 9,614 leaves in 24 trees in 043 |
| [choices](independent/choices.md) · [Python](independent/choices.py) | 036, 043 | Greedy selection for 10–26 cycles |
| [support](independent/support.md) · [Python](independent/support.py) | 060, 064, [070](independent/support_070.md) | Supporting bounds and fractional charges |
| [paths](independent/paths.md) · [Python](independent/paths.py) | 079, 082 | Short paths, affine trees and weighted cells for rims |
| [triples](independent/triples.md) · [Python](independent/triples.py) | 085, 086 | 12 configurations, 25 trees and 257 leaves for 086 |

A representative quick check is

~~~sh
python -B -X utf8 paper/v4.0/data/086-piec-duze-a/sprawdz.py
~~~

It reads the configuration list in [027](data/027-trzy-pieciokaty/sprawdz.py), checks the 12 cases against the certificate, and covers 25 trees with 257 leaves. The output distinguishes 208 direct box estimates from 49 estimates using a projection. The numbers count leaves, so one tree can contribute several times.

### What to inspect

| Claim | Written argument | Checks and inputs |
|---|---|---|
| One cycle and the square construction | [A, §§1–3](en/decompositions.pdf) | [002](data/002-cykl/check_cycle.py), [003](data/003-parzyste/check_even.py) |
| Even decompositions and the range $W/b\ge4$ | [Paper II, §5 and Appendices A–F](en/odd.pdf#page=14), [E](en/even.pdf) | [051](data/051-srednica/), [053](data/053-mala-srednica/), [056](data/056-parzyste/), [066](data/066-krotkie/), [067](data/067-cztery/) |
| Odd lengths at least seven | [B](en/long-cycles.pdf), [D, §§4–5](en/packing.pdf) | [016](data/016-dziewiec/), [017](data/017-siedem-krotka/), [018](data/018-siedem-dluga/), [047](data/047-wiele-nieparzyste/), [049](data/049-wiele-siedem/) |
| One pentagon obstruction | [C](en/pentagons.pdf) | [027](data/027-trzy-pieciokaty/), [031](data/031-blokady/), [034](data/034-sciezka-trzy/), [035](data/035-obrecz-pelna/), [041](data/041-piec-krawedzi/), [043](data/043-wybor/) |
| Fractional pentagon bounds | [D, §§6–8](en/packing.pdf) | [064](data/064-piec-styczna/), [077](data/077-piec-srednica/), [079](data/079-piec-krotkie/), [082](data/082-piec-duze/), [083](data/083-wszystkie-pakowania/) |
| Sharp pentagon bound and equality | [F](en/pairs.pdf) | [084](data/084-para-piec/), [085](data/085-piec-male-a/), [086](data/086-piec-duze-a/), [087](data/087-wzor-ostry/) |
| Odd-cycle packings, $3<W/b<4$ | [Paper II, §§2–4](en/odd.pdf) | [068](data/068-mieszanie/), [069](data/069-dwa-cykle/), [072](data/072-dowolne-wagi/) |
| Two-row inequality and odd polygons | [G](en/polygons.pdf) | [073](data/073-dwa-wiersze/), [076](data/076-krok-dwa/), [081](data/081-dlugie-listy/) |

These are entry points, not a list of independent theorems. The numbered directories retain the identifiers used by the certificates. They include intermediate estimates, tests of constructions and supporting notes in Polish. The [English manuscripts and supplements](README.md#english) give the final statements and proof order. The analytic argument in Paper II, Section 4, replaces the 216 polynomial identities of Section 3. The other finite checks remain part of the proof where cited.

### Lean

The [toolchain](../../lean-toolchain) and [Mathlib revision](../../lake-manifest.json) are pinned. With elan and the dependencies available, fetch the matching cache if necessary. Run the following in a POSIX shell.

~~~sh
lake exe cache get Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Algebra.Order.BigOperators.Group.Finset Mathlib.Data.Finset.Card Mathlib.Data.Real.Basic Mathlib.Tactic.FieldSimp Mathlib.Tactic.Linarith Mathlib.Tactic.NormNum Mathlib.Tactic.Positivity.Basic Mathlib.Tactic.Ring
python -B paper/v4.0/check.py --lean "$(elan which lean)"
~~~

On PowerShell the last command is

~~~powershell
python -B paper/v4.0/check.py --lean ((elan which lean).Trim())
~~~

The full run checks the same 67 programs and five additional files. Add `--lean-only` to skip the Python programs. The runner expects 45 axiom reports and permits only the standard axioms `propext`, `Classical.choice`, `Quot.sound`.

- [Packing.lean](data/003-parzyste/Packing.lean) covers the algebra of the two-odd-cycle bound given the geometric estimates.
- [Charge.lean](data/005-nieparzyste/Charge.lean) sums local inequalities and checks extremal expressions.
- [Geometry.lean](data/072-dowolne-wagi/Geometry.lean) derives the edge bound from Ptolemy, the triangle slack, the five-position mass estimate and its contact condition. See [hypotheses and scope](independent/geometry.md).
- [Weights.lean](data/072-dowolne-wagi/Weights.lean) covers the mixed test for $3<W/b<4$ under explicit hypotheses.
- [Rows.lean](data/073-dwa-wiersze/Rows.lean) verifies a normalised two-row argument for an odd periodic list.

The main theorems are not fully formalised. Reviewers must check the graph reductions, the translation into certified inequalities, the hypotheses passed to Lean and the assembly of the estimates. The existing v3 checks apply to the earlier triangle papers.

### Rebuild the PDFs

Use Tectonic with Latin Modern, English and Polish support, and TikZ. The first run may download TeX packages. Run the command from the directory of the master file. For example,

~~~sh
cd paper/v4.0/en
tectonic -X compile cycles.tex
tectonic -X compile odd.tex
~~~

For each supplement use the master TeX file linked in the [index](README.md#english). To build the translations use the corresponding files in [pl](pl/). The two English article sources also support pdfLaTeX for Hexagon. Include all the TeX files referenced by the master file. Hyperlinks in the published PDFs lead to the tagged edition and its [data](data/).

To regenerate the two optional reading selections in both languages, first build all the master files. Then run `python -B paper/v4.0/review.py` from the repository root with PyMuPDF (tested with 1.27.2.2). This package is needed only for PDF assembly. The script retains the original printed page numbers and maps links to the selected pages. Links to omitted sections open the full PDFs on GitHub.


## Polski

[Program sprawdzający](check.py) wymaga Pythona w wersji co najmniej 3.10. Wystarczy biblioteka standardowa. Uruchom polecenia z katalogu głównego repozytorium z włączonymi asercjami. Do sprawdzenia certyfikatów nie potrzeba programu do optymalizacji.

### Tylko praca II

~~~sh
python -B paper/v4.0/check.py --paper-ii
python -B paper/v4.0/check.py --paper-ii --independent
~~~

Pierwsze polecenie uruchamia siedem programów podstawowych. Drugie uruchamia osobne sprawdzenia dla średnicy i zakresu mieszanego. Praca II zawiera całą redukcję matematyczną. Polecenia korzystają z danych i kodu z repozytorium. Dowód analityczny z §4 pozwala pominąć tożsamości wielomianowe z §3. Obie drogi wymagają certyfikatów przy ustalonej średnicy, w tym 058, 065 i 066.

### Obie prace

~~~sh
python -B paper/v4.0/check.py --files-only
python -B paper/v4.0/check.py
python -B paper/v4.0/check.py --independent
~~~

Każde polecenie sprawdza [96 sum kontrolnych](inputs.sha256) dla 67 programów podstawowych, pięciu plików Lean i 24 plików danych. Pierwsze kończy na tym pracę. Drugie uruchamia programy podstawowe. Trzecie uruchamia 11 programów drugiego zestawu. [GitHub Actions](../../.github/workflows/review-v4.yml) sprawdza oba zestawy i Lean w osobnych zadaniach.

Drugi zestaw sprawdza wszystkie 24 zewnętrzne pliki danych i wybrane dodatkowe nierówności. Korzysta z tych samych świadków, numeracji wierszy i redukcji matematycznych. Dla 058 i 065 odczytuje stałe tabele z kodu podstawowego. Oba zestawy mają osobny kod sprawdzający. Oba napisały modele OpenAI. Drugi zestaw pomija część pomocniczych testów skalarnych i przykładów. Niezależnej recenzji nadal wymagają redukcje i przejście od nierówności do kodu.

| Druga implementacja i opis | Dane lub program podstawowy | Zakres |
|---|---|---|
| [diameter](independent/diameter.md) · [Python](independent/diameter.py) | 051, 054, 058, 065, 066, 067 | Zakresy średnicy, 19 drzew dla krótkich cykli, konstrukcje parzyste |
| [mixed](independent/mixed.md) · [Python](independent/mixed.py) | 072 | 216 tożsamości o 14 796 wyrazach przez interpolację w 72 punktach |
| [long](independent/long.md) · [Python](independent/long.py) | 014, 016–018, 047, 049 | Obręcze, ścieżki i oszacowania przeniesień |
| [short](independent/short.md) · [Python](independent/short.py) | 049 | Ścieżki jednokrawędziowe w 600 przedziałach dla siedmiokątów |
| [rims](independent/rims.md) · [Python](independent/rims.py) | 023, 035, 040 | Tabela wag, 9981 przedziałów wielowymiarowych dla obręczy i 16 748 dla ścieżek |
| [blocks](independent/blocks.md) · [Python](independent/blocks.py) | 027, 034, 037, 039, 041 | 482 drzewa dla konfiguracji blokad |
| [trees](independent/trees.md) · [Python](independent/trees.py) | 031, 043 | Dziewięć cykli, 150 liści w 8 drzewach w 031 i 9614 liści w 24 drzewach w 043 |
| [choices](independent/choices.md) · [Python](independent/choices.py) | 036, 043 | Wybór zachłanny dla 10–26 cykli |
| [support](independent/support.md) · [Python](independent/support.py) | 060, 064, [070](independent/support_070.md) | Oszacowania podporowe i opłaty ułamkowe |
| [paths](independent/paths.md) · [Python](independent/paths.py) | 079, 082 | Krótkie ścieżki, drzewa afiniczne i komórki z wagami dla obręczy |
| [triples](independent/triples.md) · [Python](independent/triples.py) | 085, 086 | 12 konfiguracji, 25 drzew i 257 liści dla 086 |

Aby szybko sprawdzić jeden z certyfikatów, uruchom

~~~sh
python -B -X utf8 paper/v4.0/data/086-piec-duze-a/sprawdz.py
~~~

Program odczytuje listę konfiguracji z [027](data/027-trzy-pieciokaty/sprawdz.py), porównuje 12 przypadków z certyfikatem i sprawdza 25 drzew o 257 liściach. W 208 liściach wystarcza bezpośrednie oszacowanie na przedziale wielowymiarowym. W pozostałych 49 program korzysta z rzutu. Jedno drzewo może zawierać wiele liści.

### Co sprawdzić

| Wynik | Dowód w tekście | Programy i dane |
|---|---|---|
| Jeden cykl i konstrukcja dla kwadratów | [A, §§1–3](pl/decompositions.pdf) | [002](data/002-cykl/check_cycle.py), [003](data/003-parzyste/check_even.py) |
| Rozkłady parzyste i zakres $W/b\ge4$ | [Praca II, §5 i dodatki A–F](pl/odd.pdf#page=14), [E](pl/even.pdf) | [051](data/051-srednica/), [053](data/053-mala-srednica/), [056](data/056-parzyste/), [066](data/066-krotkie/), [067](data/067-cztery/) |
| Długości nieparzyste od siedmiu | [B](pl/long-cycles.pdf), [D, §§4–5](pl/packing.pdf) | [016](data/016-dziewiec/), [017](data/017-siedem-krotka/), [018](data/018-siedem-dluga/), [047](data/047-wiele-nieparzyste/), [049](data/049-wiele-siedem/) |
| Jedna przeszkoda z pięciokątów | [C](pl/pentagons.pdf) | [027](data/027-trzy-pieciokaty/), [031](data/031-blokady/), [034](data/034-sciezka-trzy/), [035](data/035-obrecz-pelna/), [041](data/041-piec-krawedzi/), [043](data/043-wybor/) |
| Granice dla ułamkowych pakowań pięciokątów | [D, §§6–8](pl/packing.pdf) | [064](data/064-piec-styczna/), [077](data/077-piec-srednica/), [079](data/079-piec-krotkie/), [082](data/082-piec-duze/), [083](data/083-wszystkie-pakowania/) |
| Ostra granica dla pięciokątów i warunki równości | [F](pl/pairs.pdf) | [084](data/084-para-piec/), [085](data/085-piec-male-a/), [086](data/086-piec-duze-a/), [087](data/087-wzor-ostry/) |
| Pakowania cykli nieparzystych, $3<W/b<4$ | [Praca II, §§2–4](pl/odd.pdf) | [068](data/068-mieszanie/), [069](data/069-dwa-cykle/), [072](data/072-dowolne-wagi/) |
| Nierówność dwóch wierszy i wielokąty nieparzyste | [G](pl/polygons.pdf) | [073](data/073-dwa-wiersze/), [076](data/076-krok-dwa/), [081](data/081-dlugie-listy/) |

Tabela wskazuje miejsca, od których warto zacząć. Numery katalogów odpowiadają identyfikatorom w certyfikatach. Katalogi zawierają też wyniki pośrednie, testy konstrukcji i polskie notatki techniczne. Ostateczne sformułowania i kolejność dowodów podają [artykuły i dodatki](README.md#polski). Argument analityczny z sekcji 4 pracy II zastępuje sprawdzenie 216 tożsamości wielomianowych z sekcji 3. Pozostałe obliczenia skończone nadal wchodzą w skład dowodów w miejscach, które się na nie powołują.

### Sprawdzenie w Lean

Repozytorium określa [wersję Lean](../../lean-toolchain) i [wersję Mathlib](../../lake-manifest.json). Jeśli korzystasz z elan i masz zależności projektu, w razie potrzeby pobierz gotowe pliki Mathlib. W powłoce POSIX użyj poleceń

~~~sh
lake exe cache get Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Algebra.Order.BigOperators.Group.Finset Mathlib.Data.Finset.Card Mathlib.Data.Real.Basic Mathlib.Tactic.FieldSimp Mathlib.Tactic.Linarith Mathlib.Tactic.NormNum Mathlib.Tactic.Positivity.Basic Mathlib.Tactic.Ring
python -B paper/v4.0/check.py --lean "$(elan which lean)"
~~~

W PowerShell ostatnie polecenie ma postać

~~~powershell
python -B paper/v4.0/check.py --lean ((elan which lean).Trim())
~~~

Pełne sprawdzenie obejmuje 67 programów i pięć dodatkowych plików. Aby pominąć programy w Pythonie, dodaj opcję `--lean-only`. Program wymaga 45 raportów o aksjomatach. Dopuszcza wyłącznie standardowe aksjomaty `propext`, `Classical.choice` i `Quot.sound`.

- [Packing.lean](data/003-parzyste/Packing.lean) sprawdza część algebraiczną oszacowania dla dwóch cykli nieparzystych przy założonych nierównościach geometrycznych.
- [Charge.lean](data/005-nieparzyste/Charge.lean) sumuje lokalne nierówności i sprawdza wyrażenia ekstremalne.
- [Geometry.lean](data/072-dowolne-wagi/Geometry.lean) wyprowadza ograniczenie krawędzi z nierówności Ptolemeusza, zapas dla trójkąta, oszacowanie z testu mas na pięciu pozycjach i warunek równości. Zobacz [założenia i zakres](independent/geometry.md).
- [Weights.lean](data/072-dowolne-wagi/Weights.lean) sprawdza test mieszany dla $3<W/b<4$ przy jawnych założeniach.
- [Rows.lean](data/073-dwa-wiersze/Rows.lean) sprawdza znormalizowany argument dla dwóch wierszy listy okresowej o nieparzystej długości.

Formalizacja głównych twierdzeń jest częściowa. Recenzent powinien sprawdzić redukcje grafowe, przejście do nierówności objętych certyfikatami, założenia użyte w Lean i połączenie oszacowań. Istniejące testy v3 dotyczą wcześniejszych prac o trójkątach.

### Ponowne złożenie PDF-ów

Użyj programu Tectonic z fontami Latin Modern, obsługą języków angielskiego i polskiego oraz pakietem TikZ. Przy pierwszym uruchomieniu Tectonic może pobrać pakiety TeX. Uruchom polecenie z katalogu głównego pliku danej pracy. Dla obu polskich artykułów wykonaj

~~~sh
cd paper/v4.0/pl
tectonic -X compile cycles.tex
tectonic -X compile odd.tex
~~~

Dla każdego dodatku użyj głównego pliku TeX ze [spisu](README.md#polski). Angielskie odpowiedniki znajdują się w [en](en/). Źródła obu angielskich artykułów obsługują też pdfLaTeX wymagany w serwisie Hexagon. Dołącz wszystkie pliki TeX, które wczytuje plik główny. Odsyłacze w PDF-ach prowadzą do oznaczonego wydania i jego [danych](data/).

Aby odtworzyć dwa dodatkowe zestawy do lektury w obu językach, najpierw złóż wszystkie dokumenty źródłowe. Następnie z katalogu głównego repozytorium uruchom `python -B paper/v4.0/review.py` z pakietem PyMuPDF (sprawdzono wersję 1.27.2.2). Ten pakiet jest potrzebny tylko do łączenia PDF-ów. Program zachowuje numerację drukowaną i kieruje odsyłacze do wybranych stron. Odsyłacze do pominiętych sekcji otwierają pełne PDF-y na GitHubie.
