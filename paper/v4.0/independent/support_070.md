# Niezależny sprawdzian certyfikatów 070

Z katalogu głównego repozytorium uruchom:

    python -B -X utf8 paper/v4.0/independent/support_070.py

Wystarczy Python 3.10 lub nowszy z biblioteką standardową. Program
odczytuje dane dowodowe z katalogu `070-piec-ulamki`.
Plik `wagi.json.gz` ma 29 drzew i 378 liści. Plik `cztery.json.gz`
ma 14 drzew i 90 liści.

Sprawdzian odtwarza układy cykli, porządki punktów, cele i wiersze
nierówności. Dwie gałęzie każdego podziału pokrywają cały przedział
znormalizowanej współrzędnej. W liściu sprawdzian odejmuje nieujemną
kombinację wierszy od celu pomnożonego przez \(10^{17}\) i ogranicza
resztę na liczbach wymiernych. Dla 426 liści wystarczają przedziały.
W 11 dochodzi składnik nieujemny, a w 31 działa projekcja na końce
średnicy i wyróżniony punkt. Sprawdzenie dotyczy certyfikatów dla trójek,
czwórek i układów wybranych zachłannie. Dobór tych układów do dowodu
granicy pakowania pozostaje częścią argumentu matematycznego.

# Independent check of the 070 certificates

Run this command from the repository root:

    python -B -X utf8 paper/v4.0/independent/support_070.py

The checker needs Python 3.10 or later and its standard library. It
reads the proof data in `070-piec-ulamki`. The file `wagi.json.gz`
contains 29 trees with 378 leaves. The file `cztery.json.gz` contains
14 trees with 90 leaves.

The checker rebuilds the cycle configurations, site orders, objectives
and constraint rows. The two branches at each split cover the full
interval of the normalised coordinate. At each leaf the checker
subtracts a non-negative combination of rows from the objective
scaled by \(10^{17}\) and bounds the remainder with exact rationals.
Interval bounds suffice for 426 leaves. A non-negative buffer gives
the bound for 11 leaves, and projection to the diameter endpoints and
one marked site gives it for 31. The check covers certificates for
triples, quadruples and the greedy configurations. The reduction of
the packing bound to these configurations is part of the mathematical proof.
