# Lean check of triangle geometry in Paper II

[`Geometry.lean`](../data/072-dowolne-wagi/Geometry.lean) starts with symmetric distances in the diameter scale. It derives `wc:edge-bound` from the diameter bound, triangle inequality and Ptolemy inequality. At a diameter pair, the estimate gives the non-negative triangle slack \(g_T\).

The file applies the five-position mass test with masses \((1,1,1,z-1,z-1)\). It derives the \(q=0\) case of `weights:mixed-test` and the bound \(e_T\le M_z\). If equality holds with \(z>1\), the proof gives \(zs=1/2\) and zero triangle and Ptolemy slacks for every diameter pair. The longer-cycle reduction and the classification of the three sites remain in the manuscript.

# Sprawdzenie geometrii trójkąta w pracy II w Lean

Plik [`Geometry.lean`](../data/072-dowolne-wagi/Geometry.lean) przyjmuje symetryczne odległości w skali średnicy. Wyprowadza `wc:edge-bound` z ograniczenia średnicy, nierówności trójkąta i nierówności Ptolemeusza. Dla pary średnicowej oszacowanie daje nieujemny zapas trójkąta \(g_T\).

Plik stosuje test mas dla pięciu pozycji z masami \((1,1,1,z-1,z-1)\). Wyprowadza przypadek \(q=0\) z `weights:mixed-test` i ograniczenie \(e_T\le M_z\). Jeżeli zachodzi równość i \(z>1\), dowód daje \(zs=1/2\) oraz zerowe zapasy trójkąta i Ptolemeusza dla każdej pary średnicowej. Redukcja dla dłuższych cykli i klasyfikacja trzech punktów pozostają w manuskrypcie.
