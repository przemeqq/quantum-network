# 069 · Dwa cykle z długimi bokami

## 1. Wynik częściowy dla H55

Pracujemy w pseudometryce ptolemejskiej o średnicy $D$. Dla $D=0$
teza jest oczywista. Dalej dzielimy odległości przez $D$.
Niech $a_i$ i $b_u$ będą cyklami długości $m=2k+1$ i $n=2l+1$
o obwodach $X,Y$. Liczymy pozycje, także gdy punkty się powtarzają.
Oznaczmy
$$
R=\sum_{i,u}d(a_i,b_u),\quad F=R-lX-kY+2kl-k-l,
\qquad x=m-X,\quad y=n-Y.
$$
Niech $B$ będzie obwodem pierwszego cyklu przy kroku 2. Piszemy
$$
\eta_i=1-d(a_{i-1},a_{i+1}),\qquad B=m-\sum_i\eta_i,\qquad
\tau_{uv}=1-d(b_u,b_v)\quad(uv\in E),
$$
gdzie $E$ jest zbiorem par sąsiednich pozycji drugiego cyklu.

**Twierdzenie.** Dla dowolnych $k,l\ge1$ mamy
$$
3F\ \ge\ (l-1)(B+x-3)+(k-1)y+xy
 -\sum_i\sum_{uv\in E}\min(\eta_i,\tau_{uv}). \tag{1}
$$
Można też zamienić cykle miejscami.

W szczególności **H55 zachodzi dla trójkąta lub pięciokąta
i dowolnego cyklu nieparzystego o wszystkich bokach długości $D$**.
Wtedy $y=0$. Dla trójkąta $B+x=3$, a dla pięciokąta $B+x-3$
to dokładnie nieujemna reszta $S-2X+2$ z
[twierdzenia 11 Wang i in.](https://arxiv.org/html/2611.37796v1#Thmtheorem11),
bo suma odległości wszystkich par wynosi $S=X+B$.
Przy $y>0$ ostatnia suma w (1) może osłabić wynik.

**Drugi wynik.** Dla $k=1$ zachodzi też H55, jeżeli
$x\le1/4$ i wszystkie $\tau_{uv}\le1/4$.
Nie ma tu ograniczenia na długość ani na łączny defekt drugiego cyklu.
Dokładniejsze warunki podajemy w §4.
W [uzupełnieniu](trzecia.md) zwiększamy oba progi z $1/4$ do $1/3$.

**Zastosowanie do pakowania.** [Porównanie trzech kolejnych krawędzi](polaczenie.md)
daje H55 dla $k=1$ w zakresie $0\le y\le x\le2/3$, jeżeli
każdy bok trójkąta ma długość co najmniej $3D/5$ w skali pierwotnej.
[Dowód algebraiczny](bez-siatki.md) obejmuje cały potrzebny zakres.
[Dodatkowy sprawdzian](polaczenie.py) kontroluje dwie końcowe
nierówności w części $x\ge1/3$.

## 2. Porównanie kroków 1 i 2

Niech $E_r$ oznacza pary pozycji $\{u,u+r\}$ w cyklu długości $n=2l+1$.
Dla dowolnych $q_u\in[0,1]$ i $s_+=\max(s,0)$ mamy
$$
\sum_{uv\in E_2}(q_u+q_v-1)_+
 -\sum_{uv\in E_1}(q_u+q_v-1)_+\le l-1. \tag{2}
$$

Połóżmy $w_u=q_u-1/2$. Liniowe składniki w $s_+=(s+|s|)/2$
znoszą się, bo oba grafy mają stopnie 2. W wartości
$|w_u+w_v|$ od sumy modułów odejmujemy
$2\min(|w_u|,|w_v|)$ przy przeciwnych znakach.
Dla $0<t\le1/2$ nadajmy znak pozycjom z $|w_u|\ge t$,
a pozostałe zostawmy bez znaku. Niech $N_r(t)$ liczy pary
z $E_r$ o przeciwnych znakach. Lewa strona (2) to więc
$\int_0^{1/2}(N_1(t)-N_2(t))\,dt$.

Zawsze $N_1-N_2\le n-3$. Wystarczy sprawdzić $N_1>n-3$.

* Gdy $N_1=n-1$, wszystkie pozycje mają znaki, a jedna krawędź ma
  zgodne znaki. Obie ścieżki długości 2 przez tę krawędź mają
  końce przeciwnych znaków, więc $N_2\ge2$.
* Gdy $N_1=n-2$, jedna pozycja jest bez znaku. Istotnie, przy pełnym
  oznaczeniu $N_1$ byłoby parzyste, a dwie pozycje bez znaków
  wyłączają co najmniej trzy krawędzie. Pozostałe $n-1$ pozycji ma
  znaki naprzemienne. Końce tej ścieżki dają $N_2\ge1$.

Wartość $N_1=n$ wyklucza nieparzystość. Całkowanie daje (2).

## 3. Suma prostokątów

Połóżmy $c_i(u)=1-d(a_i,b_u)$, $C_i=\sum_u c_i(u)$, $C=\sum_i C_i$ oraz
$$
\lambda_i(u)=1+\eta_i-c_{i-1}(u)-c_{i+1}(u)\ge0.
$$
Ostatni znak wynika z nierówności trójkąta.
Ptolemeusza stosujemy do każdej pary krawędzi z różnych cykli.
Po zapisaniu odległości między cyklami jako $1-c_i(u)$ mamy
$$
XY\le2mn-4C+Q,\qquad
Q=\sum_{i,uv\in E}
\left[c_i(u)c_{i+1}(v)+c_i(v)c_{i+1}(u)\right].
$$
Zgrupujmy iloczyny przy każdym czynniku, dzieląc wynik przez 2.
Wtedy $Q=C+\sum_i L_i$, gdzie
$$
L_i=\sum_u c_i(u)
\left(\eta_i-\frac{\lambda_i(u-1)+\lambda_i(u+1)}2\right).
$$

Twierdzimy, że
$$
L_i\le(l-1)\eta_i+\sum_{uv\in E}\min(\eta_i,\tau_{uv}). \tag{3}
$$
Dla $\eta_i=0$ mamy $L_i\le0$. W przeciwnym razie weźmy
$q_u=(1-\lambda_i(u)/(2\eta_i))_+$. Ponieważ $0\le c_i(u)\le1$,
$$
L_i/\eta_i\le\sum_{uv\in E_2}(q_u+q_v-1)_+.
$$
Przez trójkąt, raz przez $a_{i-1}$ i raz przez $a_{i+1}$, mamy
$\lambda_i(u)+\lambda_i(v)\ge2(\eta_i-\tau_{uv})$ na $E_1$.
Stąd $(q_u+q_v-1)_+\le\min(1,\tau_{uv}/\eta_i)$.
Gdy którykolwiek $q$ jest zerem, lewa strona też jest zerem.
Teraz (2) daje (3).

Na koniec $F=2kl+1+lx+ky-C$. Wstawiając $X=m-x$, $Y=n-y$
do oszacowania na $XY$, dostajemy
$$
3F\ge 2(k-1)(l-1)+(l-1)x+(k-1)y+xy-\sum_i L_i.
$$
Wzór (3) i $\sum_i\eta_i=m-B$ dają (1).

## 4. Trójkąt i cykl o długich bokach

Dla $k=1$ mamy $x=\sum_i\eta_i$. Załóżmy, że na każdej krawędzi
$uv$ drugiego cyklu dla $\tau=\tau_{uv}$ zachodzą
$$
x+3\tau\le1,\qquad 2(1-\max_i\eta_i)(1-\tau)\ge1+x^2. \tag{4}
$$
Oba warunki zachodzą dla $x,\tau\le1/4$.

Zachowamy wyrazy odrzucone przy obcinaniu $q$ w §3.
Niech $w_i(u)=\eta_i-\lambda_i(u)$ i
$z_i(u)=(-w_i(u)-\eta_i)_+$. Wtedy $w_i(u)\le\eta_i$.
Dla $\eta_i>0$ mamy $2\eta_i q_u=\eta_i+w_i(u)+z_i(u)$.
Jeżeli jeden z dwóch argumentów $w_i$ spada poniżej $-\eta_i$,
to ich suma po obcięciu od dołu do $-\eta_i$ nadal jest niedodatnia.
Stąd $2\eta_i(q_u+q_v-1)_+=(w_i(u)+w_i(v))_+$.
Z definicji $2L_i=\sum_{uv\in E}[c_i(u)w_i(v)+c_i(v)w_i(u)]$.
Podstawiamy $w_i=2\eta_i q-\eta_i-z_i$ przy $\eta_i>0$.
Powtarzając (2) z tymi tożsamościami, otrzymujemy
$$
2L_i\le 2(l-1)\eta_i+\sum_{uv\in E}
\left[(w_i(u)+w_i(v))_+-c_i(u)z_i(v)-c_i(v)z_i(u)\right]. \tag{5}
$$
Dla $\eta_i=0$ zachodzi tu równość, bo $z_i=-w_i$.
Wystarczy wykazać, że na każdej krawędzi suma nawiasów po $i$
wynosi najwyżej $2x\tau$. Wtedy $\sum_i L_i\le(l-1)x+xy$
i ostatni rachunek §3 daje $F\ge0$.

### Co najwyżej jeden dodatni wyraz

Ustalmy $u,v$. Piszmy $d=1-\tau$, $f_i=d(a_i,b_u)$,
$g_i=d(a_i,b_v)$, $p_i=f_i+g_i-d\ge0$.
Ptolemeusz po zsumowaniu dla trzech boków i tej krawędzi daje,
przy $C_*=\sum_i(c_i(u)+c_i(v))$,
$$
(3-x)d\le 6-2C_*+\sum_{i\ne j}c_i(u)c_j(v)
\le6-\tfrac32 C_*+\tfrac12 x(1+\tau).
$$
Istotnie, grupując każdy iloczyn raz z lewej i raz z prawej,
korzystamy z $c_j(v)+c_k(v)\le1+\eta_i$ dla $\{i,j,k\}=\{1,2,3\}$
i z $c_i(u)+c_i(v)\le1+\tau$. Stąd
$C_*\le2+x+2\tau-x\tau/3$ oraz
$$
\sum_i p_i=6-C_*-3d\ge1-x+\tau\ge4\tau.
$$
Ponieważ $w_i(u)+w_i(v)=2\tau-p_j-p_k$,
dwa dodatnie wyrazy wymagałyby $\sum_i p_i<4\tau$.

### Pokrycie dodatniego wyrazu

Jeżeli jest taki wyraz, oznaczmy go przez
$L=w_3(u)+w_3(v)=2\tau-p_1-p_2>0$. Wtedy $x>0$.
Mamy $(f_1+f_2)+(g_1+g_2)=2-L<2$. Z Ptolemeusza i (4)
$$
f_1g_2+f_2g_1\ge(1-\eta_3)d\ge(1+x^2)/2>1/2.
$$
Porządki obu par są przeciwne, bo przy zgodnych lewa strona byłaby
co najwyżej $(f_1+f_2)(g_1+g_2)/2\le1/2$.
Ustalmy $f_1<f_2$, $g_1>g_2$ i połóżmy
$$
p=f_1,\qquad q=g_2,\qquad a=1-f_2,\qquad b=1-g_1,\qquad
A=a+b,\quad M=p+q.
$$
Wtedy $L=A-M$. Mamy $A<1$, gdyż przy $A\ge1$
byłoby $f_1g_2+f_2g_1\le 2f_2g_1\le(2-A)^2/2\le1/2$.
Co więcej,
$$
(1+x^2)/2\le1-A+ab+pq\le1-A+(A^2+M^2)/4
\le1-A+A^2/2.
$$
Zatem $A\le1-x$.

W (5) zachowajmy tylko dwa składniki odejmowane.
Z trójkąta $f_3+p\ge1-\eta_2$ i $g_3+q\ge1-\eta_1$, więc
$$
\begin{aligned}
c_1(v)z_1(u)+c_2(u)z_2(v)
&\ge b(1-a-p-\eta_1-\eta_2)+a(1-b-q-\eta_1-\eta_2)\\
&=(1-x)A-\left(2ab+bp+aq-\eta_3 A\right).
\end{aligned}
$$
Ponieważ $p\ge a-\eta_3$ i $q\ge b-\eta_3$,
mamy $ap+bq\ge a^2+b^2-\eta_3 A\ge 2ab-\eta_3 A$.
Nawias jest więc co najwyżej $AM\le(1-x)M$.
Od $L$ odejmujemy co najmniej $(1-x)L$. Pozostaje
$xL\le2x\tau$, jak wymagano.

[Sprawdzian](sprawdz.py) kontroluje zliczanie znaków, nierówność
na dwóch krokach i rachunek dla par cykli w małych tabelach.
