# Granica 3/2 i pierwsza poprawka

[Angielski preprint](CubicThreshold.pdf) zawiera obie części. Aby odtworzyć PDF, uruchom w tym katalogu Tectonic. Plik główny wczytuje [drugą część](first-order.tex).

~~~sh
tectonic -X compile CubicThreshold.tex
python -B rigidity.py
python -B crosscheck.py
~~~

## Co sprawdzić

- Część I korzysta ze współrzędnych Grenfella. Dodatek A w części II wyprowadza je z definicji. Nie korzysta przy tym z żadnego wyniku części I.
- W części I, w sekcji 3, suma dwóch deficytów przekracza $7/20-5s$ i $3/10-3s$. Kiedy odejmujemy minimum $s$ od każdego z dwóch deficytów, otrzymujemy $7/20-7s$ i $3/10-5s$. Zobacz [niezależne certyfikaty obu nierówności](../matching/README.md).
- W sekcji 4 podajemy poprawę stałej we wniosku 8.29 [Tomara v5](https://hexagonmath.org/pdf/2612.00226v5#page=45). Związek z wykładnikiem tensorowym w sekcji 5 pozostaje warunkowy.
- W części II szczególnej uwagi wymagają wybór podciągu o największej liczbie złych gwiazd, losowe kolorowanie z zachowaniem brzegu i oszacowanie przemieszczeń przy $\rho=O(1/t)$. Sprawdzenie liczbowe nie rozstrzyga tych kroków.

## Dane i weryfikacja

Program `rigidity.py` uruchamia również kontrolę części I z `verify.py`. Potrzebny jest Python 3.10 lub nowszy z włączonymi asercjami. Wystarcza biblioteka standardowa.

- W `local.json` zapisano 72 zestawy wag dla 27 narożników każdy.
- W `patches.json.gz` każdy rekord podaje cel (0 dla 6 i 1 dla 13/2), początkową liczbę złych gwiazd, listę krawędzi i drzewo. Krawędź ma dwa końce i kolor liczony od zera. Drugi koniec −1 oznacza krawędź wychodzącą. Węzeł rozgałęzienia podaje jej indeks i możliwości dołączenia nowej gwiazdy. Liść zawiera polecenie sprawdzenia naprawy albo mianownik i niezerowe wyrazy tożsamości (10).
- W `rigidity.json.gz` kolejne wiersze z dodatnimi wagami wymuszają równości w 1404 liściach. Sprawdza je część II weryfikatora.
- `crosscheck.py` sprawdza tożsamości z części I przez interpolację. Współdzieli z `verify.py` procedurę rozszerzania grafu. Sprawdza też wartości funkcji celu na przykładach do 200 wierzchołków.
