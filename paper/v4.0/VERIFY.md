# Verification · Weryfikacja

[English](#english) · [Polski](#polski) · [Manuscripts / Artykuły](README.md)

## English

The [runner](check.py) requires Python 3.10 or later and its standard library. Run from the repository root with assertions enabled. No optimiser is needed to replay the certificates.

~~~sh
python -B paper/v4.0/check.py --files-only
python -B paper/v4.0/check.py
~~~

The first command verifies the [manifest](inputs.sha256) for 94 inputs, including 67 Python programs, 4 Lean files and 23 data files. The second verifies the same manifest and runs all 67 Python programs. The manifest detects missing or altered files. The mathematical checks are performed by the programs themselves. A representative quick check is

~~~sh
python -B -X utf8 paper/v4.0/data/086-piec-duze-a/sprawdz.py
~~~

It reads the configuration list in [027](data/027-trzy-pieciokaty/sprawdz.py), checks the 12 cases against the certificate, and covers 25 trees with 257 leaves. The output distinguishes 208 direct box estimates from 49 estimates using a projection. The numbers count leaves, so one tree can contribute several times.

### What to inspect

| Claim | Written argument | Checks and inputs |
|---|---|---|
| One cycle and the square construction | [A, §§1–3](en/decompositions.pdf) | [002](data/002-cykl/check_cycle.py), [003](data/003-parzyste/check_even.py) |
| Even decompositions and the range $W/b\ge4$ | [E, §§2–8](en/even.pdf) | [051](data/051-srednica/), [053](data/053-mala-srednica/), [056](data/056-parzyste/), [066](data/066-krotkie/), [067](data/067-cztery/) |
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

The full run checks the same 67 programs and four additional files. It expects 40 axiom reports and permits only the standard axioms `propext`, `Classical.choice`, `Quot.sound`.

- [Packing.lean](data/003-parzyste/Packing.lean) covers the algebra of the two-odd-cycle bound given the geometric estimates.
- [Charge.lean](data/005-nieparzyste/Charge.lean) sums local inequalities and checks extremal expressions.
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

For each supplement use the master TeX file linked in the [index](README.md#english). To build the translations use the corresponding files in [pl](pl/). Keep sibling PDFs together and preserve the relative path to [data](data/). A browser's PDF viewer may not follow local file links. The index above supplies direct links.


## Polski

[Program sprawdzający](check.py) wymaga Pythona w wersji co najmniej 3.10. Wystarczy biblioteka standardowa. Uruchom polecenia z katalogu głównego repozytorium z włączonymi asercjami. Do sprawdzenia certyfikatów nie potrzeba programu do optymalizacji.

~~~sh
python -B paper/v4.0/check.py --files-only
python -B paper/v4.0/check.py
~~~

Pierwsze polecenie sprawdza [sumy kontrolne](inputs.sha256) 94 plików wejściowych. Wśród nich jest 67 programów w Pythonie, 4 pliki Lean i 23 pliki z danymi. Drugie polecenie dodatkowo uruchamia wszystkie 67 programów. Sumy kontrolne pozwalają wykryć zmiany i braki w plikach. Same obliczenia sprawdzają programy.

Aby szybko sprawdzić jeden z certyfikatów, uruchom

~~~sh
python -B -X utf8 paper/v4.0/data/086-piec-duze-a/sprawdz.py
~~~

Program odczytuje listę konfiguracji z [027](data/027-trzy-pieciokaty/sprawdz.py), porównuje 12 przypadków z certyfikatem i sprawdza 25 drzew o 257 liściach. W 208 liściach wystarcza bezpośrednie oszacowanie na przedziale wielowymiarowym. W pozostałych 49 program korzysta z rzutu. Jedno drzewo może zawierać wiele liści.

### Co sprawdzić

| Wynik | Dowód w tekście | Programy i dane |
|---|---|---|
| Jeden cykl i konstrukcja dla kwadratów | [A, §§1–3](pl/decompositions.pdf) | [002](data/002-cykl/check_cycle.py), [003](data/003-parzyste/check_even.py) |
| Rozkłady parzyste i zakres $W/b\ge4$ | [E, §§2–8](pl/even.pdf) | [051](data/051-srednica/), [053](data/053-mala-srednica/), [056](data/056-parzyste/), [066](data/066-krotkie/), [067](data/067-cztery/) |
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

Pełne sprawdzenie obejmuje 67 programów i cztery dodatkowe pliki. Program wymaga 40 raportów o aksjomatach. Dopuszcza wyłącznie standardowe aksjomaty `propext`, `Classical.choice` i `Quot.sound`.

- [Packing.lean](data/003-parzyste/Packing.lean) sprawdza część algebraiczną oszacowania dla dwóch cykli nieparzystych przy założonych nierównościach geometrycznych.
- [Charge.lean](data/005-nieparzyste/Charge.lean) sumuje lokalne nierówności i sprawdza wyrażenia ekstremalne.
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

Dla każdego dodatku użyj głównego pliku TeX ze [spisu](README.md#polski). Angielskie odpowiedniki znajdują się w [en](en/). Zachowaj wspólny katalog PDF-ów danego języka i ścieżkę względną do [danych](data/). Jeśli przeglądarka PDF nie obsługuje odsyłaczy do lokalnych plików, otwórz je bezpośrednio z tabeli powyżej.
