# Independent diameter verification

Run `python -B -X utf8 paper/v4.0/independent/diameter.py` from the repository root with Python 3.10 or later. The verifier uses the standard library and exact arithmetic.

| Certificate | Independently checked |
| --- | --- |
| 051 | The degree-four inequality on 10 triangles and both copies of the nine-vertex neighbour polyhedron. |
| 054 | The three consecutive endpoint bounds for `s ≤ 0.277`, `0.2831` and `0.287`. The degree-four checks accept 42, 45 and 39 triangles. |
| 058 | The degree-five inequalities on 20 intervals up to `s = 0.381`, with 695 leaves. |
| 065 | The degree-five inequalities on six intervals from `s = 0.287` to `0.327`, with 206 leaves. |
| 066 | The monochromatic edge cutoffs, colour-pattern coverage and exact affine contradictions for 19 trees with 369 leaves. |
| 067 | The range transitions, three-site algebraic identities and exact weights and objective values for 1,246 mixed even-length constructions. |

For 051–065 the implementation uses rational row reduction to enumerate vertices and direct multiplication in barycentric coordinates to bound the polynomials. It reads only the literal witness tables `ROWS` and `PARAMS` for 058 and 065. For 066 it reads the published JSON witnesses, reconstructs the indexed inequalities and checks each contradiction by its value at the box centre and the exact sum of variations to the box faces. No original checker is loaded or executed. The independent computation uses the proof reductions and the published witnesses. The geometric reductions, admissibility of pseudometrics in the paper, and the proof of the equality classification must be read in the manuscript. This verifier covers the `W/b ≥ 4` portion and does not cover the separate `3 < W/b < 4` proof.

# Niezależna weryfikacja średnicy

Uruchom `python -B -X utf8 paper/v4.0/independent/diameter.py` z katalogu głównego repozytorium. Użyj Pythona 3.10 lub nowszego. Program korzysta z biblioteki standardowej i arytmetyki dokładnej.

| Certyfikat | Zakres niezależnego sprawdzenia |
| --- | --- |
| 051 | Nierówność czwartego stopnia na 10 trójkątach i obu kopiach wielościanu sąsiada o dziewięciu wierzchołkach. |
| 054 | Trzy kolejne zakresy `s ≤ 0,277`, `0,2831` i `0,287`. Nierówności czwartego stopnia sprawdzono na 42, 45 i 39 trójkątach. |
| 058 | Nierówności piątego stopnia w 20 przedziałach do `s = 0,381`, z 695 liśćmi. |
| 065 | Nierówności piątego stopnia w sześciu przedziałach od `s = 0,287` do `0,327`, z 206 liśćmi. |
| 066 | Granice długości krawędzi jednobarwnych, pokrycie wzorów barwień i dokładne sprzeczności afiniczne w 19 drzewach z 369 liśćmi. |
| 067 | Przejścia między zakresami, tożsamości algebraiczne dla trzech punktów oraz dokładne wagi i wartości celu dla 1246 konstrukcji o mieszanych długościach parzystych. |

Dla 051–065 program wyznacza wierzchołki przez eliminację Gaussa na ułamkach i rozwija wielomiany przez mnożenie we współrzędnych barycentrycznych. Dla 058 i 065 odczytuje wyłącznie literały tabel `ROWS` i `PARAMS`. Dla 066 odczytuje opublikowane dane JSON, odtwarza nierówności i sprawdza każdą sprzeczność za pomocą wartości w środku pudełka i dokładnej sumy zmian do jego ścian. Program działa bez uruchamiania i importowania pierwotnych sprawdzianów. Korzysta z redukcji dowodu i z opublikowanych świadków. Redukcje geometryczne, dopuszczalność pseudometryk i dowód klasyfikacji równości podaje manuskrypt. Weryfikacja obejmuje zakres `W/b ≥ 4`. Osobny dowód dla `3 < W/b < 4` ma własne certyfikaty.
