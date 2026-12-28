# 049 · Short heptagon paths / Krótkie ścieżki w siedmiokątach

Run from the repository root / Uruchom z katalogu głównego repozytorium.

```sh
python -B -X utf8 paper/v4.0/independent/short.py
```

## English

The script independently checks the finite scalar inequalities in Appendix D §5 for paths of length one. It covers both numbers of assigned sites on the P side, and the Q cases with two outer sites, one outer site, one outer with one middle site, and a single middle site. It checks the common bounds used by these cases, the transfer capacities, the cross cost for two assigned sites, and the available loss and resistance budgets. The code derives its formulas from the manuscript and uses Python's standard library.

The 600 closed intervals for L cover the whole parameter range. Where the shift coefficient changes, the interval on the right covers the value at the breakpoint. For each interval, the upper bound on the diameter parameter is monotone in L. The two formulas coincide where the first reaches a squared bound of 1/36. The script uses an upper dyadic square-root bound, checks the correction bound, and recomputes the permitted loss coefficient from the two endpoint conditions.

The script subdivides the ratio z at multiples of 1/16, at the two manuscript thresholds, and at changes of the active correction bound. On each resulting interval, it fixes the upper bound on the site length and the lower bound on the directly covered share. For a fixed mass, the lower polynomial is affine in z and in L separately. The four corners therefore suffice. The script keeps the polynomial coefficients rational and finds the common permissible range of dyadic masses by an exact integer square root of the discriminant. It checks all four inequalities by substitution at the chosen mass. The dyadic grid restricts the search for witnesses only. The parameter intervals remain continuous.

For Q configurations with an outer site, the script certifies the entire X interval by subdivision where needed. Each tested interval uses the manuscript bounds on X and Y and charges the corresponding coefficient of R. All mass and mass-times-length bounds are taken over certified z intervals. For the one-outer-site branch, replacing the mass sum by its upper bound can only reduce the final gain, since u < 1/(1−E). For the small-X middle branch, the corresponding coefficient of mass is at most −1/(1−E) + Z/2 < 0 since Z ≤ 2u. The large-X middle branch checks both endpoints of the remaining correction range, from zero to u times the local excess.

The check assumes the manuscript's geometric reduction, energy identities, and edge-loss allocations. It covers the scalar conditions for the short branch of 049. The separate 017 certificate, the single-cycle estimate, longer paths, rims, and the full theorem lie outside this check.

## Polski

Skrypt niezależnie sprawdza skończony zestaw nierówności skalarnych z dodatku D §5 dla ścieżek długości jeden. Obejmuje jeden i dwa przypisane punkty po stronie P oraz cztery warianty po stronie Q. Są to dwa punkty skrajne, jeden skrajny, skrajny ze środkowym i sam środkowy. Skrypt sprawdza wspólne oszacowania tych przypadków, dopuszczalne masy przenosin i koszt wzajemny pary. Sprawdza też dostępny udział straty i współczynnika przy R. Wzory pochodzą z manuskryptu. Skrypt używa biblioteki standardowej Pythona.

Cały zakres L pokrywa 600 domkniętych przedziałów. W punktach zmiany współczynnika przesunięcia stosuje się przedział po prawej. Na każdym przedziale górna granica parametru średnicy rośnie wraz z L. Oba wzory dają tę samą granicę w punkcie, w którym kwadrat pierwszej granicy osiąga 1/36. Skrypt zaokrągla pierwiastek w górę do ułamka dwójkowego, kontroluje granicę poprawki i wyznacza dopuszczalny współczynnik straty z warunków na końcach przedziałów.

Skrypt dzieli zakres z w wielokrotnościach 1/16, na dwóch progach z manuskryptu i w punktach zmiany aktywnego ograniczenia poprawki. Dla każdej części ustala górną granicę długości i dolną granicę części rozliczanej bezpośrednio. Po ustaleniu masy badaną nierówność ogranicza funkcja afiniczna osobno w z i w L. Wystarczą więc cztery narożniki. Skrypt zachowuje dokładne współczynniki wymierne i oblicza wspólny zakres dopuszczalnych mas dwójkowych przez całkowity pierwiastek wyróżnika. Sprawdza wybraną masę przez podstawienie do czterech nierówności. Siatka dwójkowa ogranicza wybór mas. Przedziały parametrów pozostają ciągłe.

W wariantach Q z punktem skrajnym skrypt w razie potrzeby dzieli zakres X, aż sprawdzi go w całości. W każdym przedziale stosuje granice z manuskryptu dla X i Y oraz uwzględnia odpowiedni koszt przy R. Granice dla mas i iloczynów masy przez długość pochodzą ze sprawdzonych przedziałów z. W wariancie z jednym punktem skrajnym podstawienie górnej granicy sumy mas może tylko zmniejszyć końcowy zysk, bo u < 1/(1−E). W wariancie środkowym dla małego X współczynnik przy masie jest nie większy niż −1/(1−E) + Z/2 < 0, bo Z ≤ 2u. Dla dużego X skrypt sprawdza oba końce pozostałego zakresu poprawki, od zera do iloczynu u i lokalnej nadwyżki.

Sprawdzenie przyjmuje redukcję geometryczną, tożsamości energii i przydziały strat z manuskryptu. Obejmuje warunki skalarne krótkiej gałęzi 049. Osobny certyfikat 017, oszacowanie dla pojedynczego cyklu, dłuższe ścieżki, obręcze i pełne twierdzenie są poza zakresem.
