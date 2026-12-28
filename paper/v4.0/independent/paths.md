# Independent checks of path and rim certificates / Niezależne sprawdzenie certyfikatów ścieżek i obręczy

## English

Run with Python 3.10 or later from the repository root.

```sh
python -B -X utf8 paper/v4.0/independent/paths.py
```

- **079.** Checks all four parameter intervals for each of the 34 configurations. Covers 136 trees and 1568 leaves. Direct interval bounds settle 1375 leaves and projection settles 193. [Proof](../en/packing-short.tex) · [Data](../data/079-piec-krotkie/certyfikat.json.gz)
- **082.** Checks the configuration and parameter coverage of all 121 affine trees and bounds their 5156 residuals. For rims of lengths five and seven, checks the parameter intervals, midpoint splits, empty-cell markers and local and global bounds in 636 weighted cells. The local inequalities are evaluated with exact fractions. [Proof](../en/packing-small.tex) · [Rim inequalities](../en/pentagons-rim.tex) · [Data](../data/082-piec-duze/duze.json.gz)

The scripts generate the affine forms from the stated inequalities and read both certificates directly. The mathematical reduction to the configurations, the mass and distance inequalities, and the error estimates for projection are justified in the written proofs. The separate certificate 040 is outside this check.

## Polski

Uruchom polecenie z katalogu głównego repozytorium. Użyj Pythona 3.10 lub nowszego.

```sh
python -B -X utf8 paper/v4.0/independent/paths.py
```

- **079.** Sprawdza cztery przedziały parametru dla każdej z 34 konfiguracji. Obejmuje 136 drzew i 1568 liści. Ograniczenia przedziałowe wystarczają w 1375 liściach, a projekcja w pozostałych 193. [Dowód](../pl/packing-short.tex) · [Dane](../data/079-piec-krotkie/certyfikat.json.gz)
- **082.** Sprawdza pokrycie konfiguracji i parametrów dla 121 drzew oraz ograniczenia reszt w 5156 liściach. Dla obręczy długości pięć i siedem sprawdza przedziały parametru, podziały na połowy, znaczniki pustych obszarów i ograniczenia lokalne oraz globalne w 636 obszarach z wagami. Nierówności lokalne oblicza na dokładnych ułamkach. [Dowód](../pl/packing-small.tex) · [Nierówności dla obręczy](../pl/pentagons-rim.tex) · [Dane](../data/082-piec-duze/duze.json.gz)

Programy odtwarzają formy afiniczne z podanych nierówności i bezpośrednio odczytują oba certyfikaty. Redukcję do konfiguracji, nierówności dla mas i odległości oraz oszacowanie błędu projekcji uzasadniają dowody pisemne. Osobny certyfikat 040 pozostaje poza zakresem tego sprawdzenia.
