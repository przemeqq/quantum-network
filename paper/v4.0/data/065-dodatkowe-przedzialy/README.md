# 065 · Dodatkowe przedziały dla pakowania cykli różnych długości

Dla dopuszczalnej pseudometryki o średnicy $D=1-s^2$, $0\le s\le.327$,
i każdego cyklu nieparzystego długości $m$ o obwodzie $Y_C$ mamy
$$
\boxed{\displaystyle
e=Y_C/D-(m-1)\le\frac{s}{1-s}+\frac{2(2s-1/2)^2}{D}.}
$$
Przy $m=2k+1\ge7$ można zatem w liczniku drugiego składnika
zastąpić współczynnik 2 przez $k-1$.

Do $s=1/4$ stosujemy [051](../051-srednica/README.md).
Pozostałe zakresy pokrywa $e\le M_z(s)=((z+1)s^2+1/(4z))/D$.

| Od $s$ | Do $s$ | $z$ | Dowód |
|---:|---:|---:|---|
| .25 | .277 | 2 | [054](../054-dalsza-srednica/README.md) |
| .277 | .2831 | 2.05 | 054 |
| .2831 | .287 | 2.1 | 054 |
| .287 | .30 | 2.294 | [sprawdzian](sprawdz.py) |
| .30 | .31 | 2.396 | sprawdzian |
| .31 | .32 | 2.473 | sprawdzian |
| .32 | .325 | 2.55 | sprawdzian |
| .325 | .326 | 2.588 | sprawdzian |
| .326 | .327 | 2.596 | sprawdzian |

Ostatnie sześć wierszy stosuje dowód i sprawdzian
z [058](../058-srednica-ogolna/README.md) z innymi parametrami
przenoszenia mas i podziału na trójkąty. Kody drzew mają ten sam format.
Wystarczają warianty 0 i 1 z §2 tamtej notatki oraz $\gamma=0$.
Sprawdzam każdy przedział osobno z podaną dolną i górną granicą $s$.

Dla $a=1/(2s)$ mamy
$$
M_z(s)-\frac{s}{1-s}=\frac{s^2}{D}\frac{(z-a)^2}{z}.
$$
W każdym wierszu sprawdzian potwierdza $(z-a)^2\le2z(2-a)^2$ przy
lewym końcu przedziału. W pierwszym wierszu jest to oczywiste
w całym zakresie. W pozostałych wystarcza lewy koniec, gdyż iloraz
$(z-a)/(2-a)=1+(z-2)/(2-a)$ nie rośnie przy wzroście $s$.
To dowodzi tezy.

Uruchom `python -B -X utf8 paper/v4.0/data/065-dodatkowe-przedzialy/sprawdz.py`.
Program importuje funkcje z 058 i sprawdza dodatkowe wiersze. Pierwotne
wiersze sprawdza `python -B -X utf8 paper/v4.0/data/058-srednica-ogolna/sprawdz.py`.
