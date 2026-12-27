# Równość dla pięciokątów w przedziale $2\nu\le T<3\nu$

Przyjmijmy założenia [087](README.md) z $n=5$ i pakowanie
o wadze dokładnie $\nu$. Rozpatrujemy tylko cykle dodatniej wagi
i ich wierzchołki. Piszemy
$$
 p=3\nu-T,\quad r=T-2\nu,\quad a_*=\frac{r}{8p+10r}.
$$

## 1. Twierdzenie

Przy $2\nu<T<3\nu$ następujące warunki są równoważne.

1. $\kappa_{\rm P}=P_5(T,\nu)$.
2. Istnieje kolorowanie A, B, S o wagach między klasami
   $(8p+10r,2r,2r)$, odpowiednio dla AB, AS, BS.

W tym przypadku **każda** optymalna pseudometryka po utożsamieniu
pozycji w odległości zero ma dokładnie trzy pozycje i powyższy
profil. Odległości to $1-a_*^2,(1+a_*)/2,(1+a_*)/2$.
Każde pakowanie wagi $\nu$ pokrywa wszystkie pojemności. Używa
wyłącznie par o sumie wag $p$ i trójek o sumie wag $r$.
Każda para ma osiem krawędzi AB. W każdej trójce dwa pięciokąty
mają po jednej pozycji S i po jej usunięciu naprzemienną ścieżkę.
Trzeci pięciokąt ma cztery krawędzie AB. Pozostałe krawędzie,
po dwie na parę i po jednej na trójkę, są jednobarwne.

Przy $T=2\nu$ warunkiem koniecznym i wystarczającym jest cięcie
wagi $4T$. Na aktywnych wierzchołkach każda optymalna tabela ma
wówczas dokładnie dwie pozycje, w odległości 1.

Wystarczalność w obu przypadkach wynika z odpowiedniej konstrukcji
dwóch albo [trzech punktów](../002-cykl/README.md) i (1) w 087.

## 2. Pojedynczy cykl nasycający test

Niech $0<a<1/10$, $s=a$, $D=1-s^2$, $L=1/(2a)$,
$M=a/(1-a)$. Pracujemy z pseudometryką o średnicy $D$
i piszemy $e_C=Y_C/D-4$. Dla każdego cyklu mamy $e_C\le M$.
Jeżeli jeden z nich spełnia $e_C=M$, to ma pozycje P, Q, S
jak w twierdzeniu, a każda para średnicowa całej tabeli jest parą P, Q.
Wynika to z [004, §§2–4](../004-rownosc/README.md) dla $k=2<L$.
Wystarczy tam równość w (1) pracy 004 na tym jednym cyklu i dowolnej
parze średnicowej. Dla dowolnego kolejnego cyklu z $e_C=M$ działa
ta sama para. Test mas $L,L,1$ na P, Q, S wymusza tę samą pozycję S
na każdym takim cyklu.

## 3. Równość w nierówności dla trójek

W oznaczeniach [084](../084-para-piec/README.md) niech $0<a<1/10$.
Przypuśćmy, że niezgodna trójka ma sumę obwodów $12+2a-10a^2$.
Oznacza to $\sum_C e_C=2M_6$.
Każdy z trzech cykli ma $e_C\ge2(M_6-M_4)=4\delta/D$ z (8) w 084.

Pokażemy, że co najmniej jeden ma $e_C=0$. Gdyby wszystkie
trzy były dodatnie, stosowałaby się ta sama redukcja do 12 układów
co przy przekroczeniu granicy. Dla $5<L\le7$ wniosek daje
[086, §3](../086-piec-duze-a/README.md).
Rozważmy $L>7$. W [085](../085-piec-male-a/README.md) możemy teraz
używać $\sum_C g_C\le G$ zamiast $<G$. Ścisłe oszacowania w §1,
w tym $\ell_J,\ell_y<1/3$, zachodzą też dla tego słabszego założenia.

W §2 pracy 085 współczynnik $12L/7+2z$ przy $\delta/D$ w nawiasie
jest **większy** niż $2L$, bo $z=(L-5)/2$ i $L>7$. Stąd przy
$\delta>0$ każdy wykorzystany test ma dodatni zapas. W §3 sumuje
się dwa testy, ewentualnie po uśrednieniu, a w §4 używa jednego
osiągającego maksimum. W obu przypadkach dostalibyśmy
$\sum e_C<2M_6$. Zatem $\delta=0$, a $M_6=M$ z §2 powyżej.
Dla nasycenia testu z 085, §2 konieczne jest teraz $F=0$,
bo $z>0$ i już test pierwotny bez mieszania ma przyrost energii
najwyżej $LM$. Sam test pierwotny również musi być nasycony.

**Ścieżka długości 1.** Dodatnia poprawka $\xi_c>0$ w wybranym
teście z dodatkowym ruchem dałaby
$(1+\ell_d)\ell_J-\xi_c\ge(1-\ell_c)\ell_J>0$, więc $F>0$.
Również w przypadku uśrednienia w §3 test z dodatkowym ruchem
ma dodatnią wagę. Zatem nie może wystąpić taka wybrana poprawka.
W obu testach bazowych $F=0$ wymusza $R_{cd}=R_{fg}=0$.
Żadna dodatnia poprawka nie może pozostać bez wyboru, gdyż
w przypadku $c'\ge.3$, $\xi_c\le0<\xi_d$ mamy
$\xi_d\le d'H\le R_{cd}/2$.
W rozliczeniu końców z §3 pozostaje zatem niewykorzystane
$V_i=v\ell_i+B_0t_i$ przy każdym z $f,g$. Ponieważ $v>0$,
równość wymusza $\ell_f=\ell_g=0$.
Wtedy $e_{C_0}\le0$, wbrew założeniu.

**Trójkąt albo ścieżka długości 3.** W §4 pracy 085 bierzemy
test osiągający $d=\max(0,\max_J W_J)$.
Jeśli $d>0$, to $\ell_J>0$ dla wybranego $J$, a więc
$(1+n)\ell_J-\xi_i>0$ i ponownie $F>0$. Dlatego $d=0$.
Bierzemy test bazowy, w którym $F=0$ wymusza $R=R'=0$.
Na ścieżce ponadto $m=\ell_f+\ell_g=0$. Istotnie współczynnik
$-1/2+21q/8+6q^2$ z rozliczenia (4) jest najwyżej $-1/392$.
Przy $d=0$ nierówność (6) i dodatnie $a_i$ w 085 wykluczają
wszystkie $C_J>0$.

W obu układach każdy z punktów głównych ma w teście bazowym masę
1, a główne punkty są parami połączone krawędziami o $R_{ij}=0$.
Po zsumowaniu mas na P, Q pozostaje dodatnia masa w każdym z nich.
Gdyby dwa punkty główne miały $\ell_i,\ell_j>0$, nierówność
$R_{ij}\ge\ell_i t_j+\ell_j t_i$ dałaby $t_i=t_j=0$.
W teście nasyconym pochodne energii w $i$ i P muszą być równe,
bo obie masy są dodatnie i wolno przesuwać małą masę w obie strony.
Tymczasem pochodna w $i$ jest większa. Różnica wkładów P i $i$
wynosi $(m_P-1)\ell_i>0$, gdyż $m_P\ge L-2>1$.
Punkt Q nie daje różnicy, a pozostałe punkty główne dają
$p_{ij}-\ell_j=\ell_i$. Zatem co najwyżej jeden punkt główny ma
$\ell_i>0$. Co najmniej jedna krawędź jednobarwna ma oba końce
w P. Na odpowiadającym jej cyklu $Y_C\le4D$, wbrew dodatniości $e_C$.

Dowodzi to, że jeden cykl w trójce ma $e_C=0$, więc $\delta=0$,
a pozostałe dwa mają $e_C=M$.

## 4. Pozycje na trzecim cyklu

Z §2 dwa cykle o $e_C=M$ używają tych samych trzech pozycji.
Na trzecim cyklu $C=(c,J,y,Z,d)$ mamy $Y_C=4D$.
Przy $s<1/10$ wniosek o jednej krawędzi jednobarwnej w
[019, §4](../019-piec/README.md) działa także przy $e_C=0$,
bo $94s^2/9-23/72<0$ oraz $e_C<1/2$.
Krawędzią tą jest $cd$. W skali $p=d/D$ mamy jak w §1 pracy 085
$$
 g_C=\sum_{i\in C}h_i\le LM/(L-2)\le5/27,\qquad
 \ell_J,\ell_Z\le g_C+\tfrac59 M,\qquad
 2(1-M)\ell_y\le g_C+h_y.
$$
Pierwsza nierówność wynika z 004. Dwie kolejne wynikają z Ptolemeusza
i trójkąta jak w 085 z granicami $h_i\le M\le1/9$ oraz
$\ell_i\le5/9$. Zatem $\ell_J,\ell_Z,\ell_y<1/3$.
Punkt S ma obie odległości do P,Q większe niż $1/2$ w tej skali,
więc nie może wystąpić na pozycjach wewnętrznych.

Gdyby jeden koniec $cd$ był S, a drugi nie, obecne barwy P, Q, S
po przypisaniu wszystkim pozostałym punktom barwy bliższego końca
dawałyby zgodność. Oba końce nie mogą jednocześnie być S, bo wtedy
pozostałe cztery krawędzie miałyby długość $D$, co wyklucza §2.
Jeżeli któryś koniec nie należy do sumy zbiorów wierzchołków
dwóch poprzednich cykli,
można mu nadać S i znów uzyskać zgodność. Oba końce występują
zatem na tamtych cyklach i mają tę samą barwę P albo Q.
Stąd $d(c,d)=0$. Pozostałe cztery krawędzie są średnicowe.
Każda łączy P i Q.

## 5. Złożenie w całym grafie

Niech $2\nu<T<3\nu$. W razie równości w 087 mamy $a=a_*\in(0,1/10)$
przez ścisłą wklęsłość funkcji kwadratowej w $a$.
Niewykorzystana pojemność dałaby dodatnią stratę, gdyż
$2a-2a^2-(a-3a^2)=a+a^2>0$. Podrodzina rozmiaru $m>4$
również daje stratę co najmniej $(m-4)(a+a^2)$ na jednostkę.
Przy $m=4$ równość wymaga $e_C=M_4$ na wszystkich czterech cyklach.
Przy $\delta>0$ jest to niemożliwe przez wzmocnienie na końcu §3
w 084. Przy $\delta=0$ daje zgodność przez §2 powyżej.
Pozostają pary i trójki. Z całkowitej pojemności i sumy ich wag
dostajemy dokładnie $p$ oraz $r$. W szczególności istnieje trójka.
Jej równość wymusza $\delta=0$, a wszystkie trójki używają tych samych
pozycji przez §§2–4.

W każdej parze suma obwodów musi być równa $8D$. Para ma zatem
cztery wierzchołki wspólne, gdyż $D>99/100$. W oznaczeniach
084, §§2–3, działa nadal $K=w$, $w\le a^2$, a dowód (6) wymaga
tylko tych słabych granic. Stosujemy (7) do dowolnego cyklu
z $e_C=M$ z trójki. Bez składnika $G$ test jest nasycony.
Zatem
$$
 0\ge G\ge \frac{x^2}4\left(\frac57w+
                  \left(\frac{12}7-\frac4x\right)t\right),\qquad x=L-2>3.
$$
Wynika stąd $w=t=0$, więc wszystkie cztery szprychy i cztery
krawędzie między grupami w klice są średnicowe. Z §2 wszystkie
wierzchołki pary leżą w P albo Q. W parze uzyskujemy profil
$(8,0,0)$, w trójce $(10,2,2)$. Sumowanie z wagami daje tezę,
bo każda pojemność została wykorzystana.

Przy $T=2\nu$ wszystkie podrodziny są parami i wykorzystują całą
pojemność. Dla równości każda ma sumę obwodów 8. W każdej
parze są dokładnie cztery wspólne wierzchołki. Mniejsza liczba daje
zgodność, a pięć wspólnych wierzchołków daje granicę $25/4<8$
jak w [084, §1](../084-para-piec/README.md). Z ograniczenia
$4+4D$ wynika $D=1$. Każda szprycha ma długość 1.
Przy dowolnej parze średnicowej P,Q test mas daje
$d(i,P)+d(i,Q)=1$ dla każdego $i$. Dla kolejnej pary średnicowej
$i,j$ przy $u=d(i,P)$ i $v=d(j,P)$ Ptolemeusz daje
$1\le u(1-v)+v(1-u)\le1$. Równość wymusza $\{u,v\}=\{0,1\}$.
Każdy wierzchołek pary należy do szprychy, więc wszystkie są w P lub Q.
Stąd odpowiednie cięcie ma wagę $4T$.
