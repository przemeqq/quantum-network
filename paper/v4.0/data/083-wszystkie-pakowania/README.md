# 083 · Ułamkowe pakowania niezgodnych podrodzin dla każdej długości od 4

## 1. Wynik

Niech krawędzie skończonego grafu prostego będą rozłożone na $t\ge1$
cykli długości $n\ge4$. Wierzchołki mogą się pokrywać. Przy parzystym
$n$ podrodzina jest zgodna, gdy jej suma jest dwudzielna. Przy nieparzystym
$n$ zgodność oznacza wspólne kolorowanie A, B, S z jedną pozycją S
w każdym cyklu i naprzemienną ścieżką A, B po usunięciu S.

Każdej niezgodnej podrodzinie $I$ przypiszmy wagę $\alpha_I\ge0$.
Dla każdego cyklu $C$ zakładamy $\sum_{I\ni C}\alpha_I\le1$.
Piszemy $\nu=\sum_I\alpha_I$, więc $0\le2\nu\le t$.
W [modelu ptolemejskim](../002-cykl/README.md) zachodzi
$$
\boxed{\displaystyle
\kappa_{\rm P}(G)\le
\begin{cases}
 nt-2\nu+\dfrac{\nu^2}{nt-4\nu},&n\ \text{parzyste},\\[5pt]
 (n-1)t+\dfrac{(t-\nu)^2}{4((n-2)t+\nu)},&n\ \text{nieparzyste}.
\end{cases}}                                                     \tag{1}
$$
Obie prawe strony maleją z $\nu$. Dla parzystych długości wystarczy
$\nu/(nt-4\nu)\le1/4$. Można wziąć optymalną wagę i maksymalizować
ją po wszystkich rozkładach. Przy $n=4$ dostajemy
$4t-\kappa_{\rm P}\ge2\nu-\nu^2/[4(t-\nu)]$.

Przy $n=5$ i $2\nu\le t\le3\nu$ mamy dodatkowo
$$
 \boxed{\kappa_{\rm P}\le4t+(t-2\nu)/10.}                       \tag{2}
$$
Poniżej opisujemy dokładnie, kiedy podajemy konstrukcje ostre.
Wyniki są niezależne od problemu przeniesienia granic na rangę tensorów.

## 2. Dowód (1)

| Długość | Dowód |
|---|---|
| Parzysta od 4 | [056](../056-parzyste/README.md). Obejmuje także opis równości. |
| Nieparzysta od 9 | [047](../047-wiele-nieparzyste/README.md). |
| 7 | [049](../049-wiele-siedem/README.md). |
| 5 | Argument poniżej. |

Niech $n=5$. Ustalmy jedną dopuszczalną tabelę $d$ o średnicy
$D=1-s^2$, $s\ge0$. Niech $Y_C$ będzie obwodem cyklu $C$. Piszemy
$$
 u=\max_C(Y_C-4),\quad Z_I=\sum_{C\in I}(Y_C-4),\qquad
 F(x)=\frac{(x-1)^2}{4(3x+1)}.
$$
Dla $\nu=0$ wystarczy sumować $Y_C\le49/12$. Przy $\nu>0$ celem jest
$\sum_C(Y_C-4)\le\nu F(t/\nu)$.

1. Gdy $u\ge115/1444$, wystarcza [064, (1)](../064-piec-styczna/README.md)
   z $x=t/\nu$. Przy $s\le1/7$ tezę daje
   [079](../079-piec-krotkie/README.md) z redukcją
   [077](../077-piec-srednica/redukcja.md).
2. Pozostaje $s>1/7$, $u<115/1444<4/49$. Dla każdej niezgodnej
   podrodziny $I$ rozmiaru $m$ zachodzi
   $$
       Z_I\le (4m-8)/49.                                        \tag{3}
   $$
   Przy $m=2$ używamy [ograniczenia przez 8](../005-nieparzyste/pieciokaty.md).
   Dla $3\le m\le8$ jest to [082](../082-piec-duze/README.md).
   Przy $m\ge9$ stosujemy [057, (1)](../057-piec-listy/README.md)
   z $j=9$, skąd $Z_I\le F(9)+(m-9)u\le(4m-8)/49$.
3. Mnożymy (3) przez $\alpha_I$ i za niewykorzystaną część pojemności
   każdego cyklu doliczamy najwyżej $4/49$ na jednostkę. Otrzymujemy
   $$
    \sum_C(Y_C-4)\le\frac{4t-8\nu}{49}
      =\nu F(t/\nu)-\frac{(t-9\nu)^2}{196(3t+\nu)}.
   $$
To kończy dowód. Ograniczenia z punktów 1 i 2 dotyczą tej samej
tabeli dla wszystkich podrodzin, również gdy mają wspólne cykle.

## 3. Dowód (2)

Niech $p_0$ będzie łączną wagą par. Ponieważ
$2p_0+3(\nu-p_0)\le t$, mamy $p_0\ge3\nu-t$.
Z [045](../045-wzor/README.md) każda para niezgodna traci co najmniej
$1/6$ względem sumy osobnych optimów. Dla $m\ge3$ strata wynosi co najmniej
$$
 m/12-F(m)=7/36-4/[9(3m+1)]\ge3/20.
$$
Po zsumowaniu z wagami strata wynosi co najmniej
$3\nu/20+p_0/60\ge(12\nu-t)/60$. Odjęcie od $49t/12$ daje (2).
Różnica prawych stron (1) i (2) to $(9\nu^2-t^2)/[20(3t+\nu)]$.
Zatem (2) jest ściśle silniejsze dla $t<3\nu$.

## 4. Wagi rzeczywiste i wspólne krawędzie

Niech teraz $C_i$ będą dowolną skończoną listą cykli długości $n$
w jednym grafie, a $c_i\ge0$ ich wagami. Dopuszczamy powtórzenia i
wspólne krawędzie. Ustalmy
$$
 T=\sum_i c_i>0,\quad w_e=\sum_{i:e\in C_i} c_i,\qquad
 \sum_{I\ni i}\alpha_I\le c_i.
$$
Do pakowania bierzemy tylko niezgodne $I$, **w których cykle są
rozłączne krawędziowo wewnątrz danego $I$**. Wzory (1) i (2)
pozostają prawdziwe dla $\kappa_{\rm P}(G,w)$ i $t=T$. Zera
na pozostałych krawędziach nie zmieniają celu.

**Dowód.** Dla wymiernych $\alpha_I$ i niewykorzystanych pojemności
$q_i=c_i-\sum_{I\ni i}\alpha_I$ weźmy wspólny mianownik $L$.
Tworzymy rozłączną sumę $L\alpha_I$ kopii każdej podrodziny $I$
i $Lq_i$ kopii każdego pojedynczego cyklu. W obrębie jednej kopii
$I$ zachowujemy wszystkie utożsamienia wierzchołków. Otrzymujemy
graf prosty z $LT$ cyklami i pakowaniem wagi $L\nu$.

Dowolną dopuszczalną tabelę z grafu wyjściowego przenosimy na kopie
przez przypisanie każdego wierzchołka jego oryginałowi. Ptolemeusz
i trójkąty pozostają prawdziwe, a w teście mas wystarczy dodać masy
przy tym samym oryginale. Suma długości na kopiach jest równa
$L\sum_e w_ed_e$. Stosujemy wynik z §§2–3 i dzielimy przez $L$.

Dla wag rzeczywistych przybliżamy **osobno** nieujemne $\alpha_I,q_i$
nieujemnymi liczbami wymiernymi i odtwarzamy z nich $c_i$. Przy
ustalonej tabeli obie strony zależą ciągle od tych liczb. Nierówność
z dowodu (2) jest ważna też poza zakresem, w którym ją stosujemy.
Można więc przejść do granicy również w punkcie $T=3\nu$. Na końcu
maksymalizujemy po tabelach.

## 5. Osiągalność

Dla parametrów całkowitych w tabeli można wybrać graf spójny i wagi
jednostkowe. W wersji z §4 można osiągnąć te same prawe strony dla
**każdych rzeczywistych** $T,\nu$ we wskazanych zakresach.

| Długość | Warunek | Osiągana granica | Budowa |
|---|---|---|---|
| Parzysta od 4 | $T\ge2\nu$ | (1) | [Para i cykle dodatkowe](../056-parzyste/README.md) |
| Nieparzysta od 7 | $T\ge2\nu$ | (1) | [Para i cykle dodatkowe](../010-trzy-klasy/README.md) |
| 5 | $T\ge3\nu$ | (1) | [Trójka i cykle dodatkowe](../005-nieparzyste/pieciokaty.md) |
| 5 | $T=2\nu$ | (2) | [Para o czterech wspólnych wierzchołkach](../005-nieparzyste/pieciokaty.md) |

Przy $\nu>0$ używamy jednej wskazanej niezgodnej grupy rozmiaru
$h\in\{2,3\}$. Każdy jej cykl ma wagę $\nu$. Dodajemy jeden cykl wagi
$T-h\nu$, jeżeli ta liczba jest dodatnia. Przy $\nu=0$ wystarcza jeden
cykl. Łączymy składniki wyłącznie w jednym wierzchołku klasy A.
Dla wag jednostkowych bierzemy odpowiednio $\nu$ grup i $T-h\nu$ cykli.

W pierwszym wierszu wagi między A, B, S to
$(nT-4\nu,2\nu,2\nu)$. W drugim i trzecim są równe
$((n-2)T+\nu,T-\nu,T-\nu)$. W ostatnim są to $(4T,0,0)$.
Dla profilu $(a,b,b)$ z tej listy
[trzy punkty](../002-cykl/README.md) z parametrem $b/(2a)$ dają
$a+b+b^2/(4a)$, dokładnie wartość z tabeli. Ścisła monotoniczność (1)
lub ograniczenie pojemności przy $T=2\nu$ pokazują, że w żadnym
z tych przykładów nie ma pakowania o większej wadze.

## 6. Pozostały przedział dla pięciokątów

Przy $2\nu<T<3\nu$ kładziemy $p=3\nu-T$ i $r=T-2\nu$.
Wtedy $T=2p+3r$, $\nu=p+r$. Osiągalna jest wartość co najmniej
$$
 \boxed{4T+\frac{r^2}{8p+10r}
        =4T+\frac{(T-2\nu)^2}{2T+4\nu}.}                         \tag{4}
$$
Łączymy parę wagi $p$ i trójkę wagi $r$ z dwóch ostatnich wierszy.
Ich wspólny profil to $(8p+10r,2r,2r)$, co daje (4).
Przy całkowitych $p,r$ można użyć $p$ par i $r$ trójek o wagach
jednostkowych. Wtedy również $T=t$.

W tym rozkładzie optymalna waga pakowania jest dokładnie $\nu$.
W trójce z [005](../005-nieparzyste/pieciokaty.md) łączymy w 0 i
usuwamy drugi cykl. Zostają dwa pięciokąty o trzech wspólnych
wierzchołkach. Nadajemy S wierzchołkowi 4. Na ścieżkach $0,1,2,3$
i $6,3,7,1$ nadajemy po kolei A, B, A, B.
W każdej parze zostawiamy jeden cykl i nadajemy A w punkcie połączenia.
Zatem każda niezgodna podrodzina musi zawierać któryś z usuniętych
cykli. Suma ich pojemności to $\nu$.

Między (2) i (4) pozostaje $4pr/[5(8p+10r)]$.
Największa różnica w przeliczeniu na cykl jest mniejsza niż $1/100$,
bo $(2p+3r)(8p+10r)-80pr=16p^2-36pr+30r^2>0$.
Przykład przy $t=5,\nu=2$ daje $20+1/18$
jako dolną granicę oraz $20+1/10$ jako górną.
Dokładne maksimum (4) w tym przedziale ustala późniejszy
[dowód 087](../087-wzor-ostry/README.md).

[Sprawdzian](sprawdz.py) przegląda wszystkie kolorowania obu małych
układów i sprawdza rachunek dla 8419 profili wymiernych. Pełny dowód
wykorzystuje też sprawdziany z wcześniejszych części.
