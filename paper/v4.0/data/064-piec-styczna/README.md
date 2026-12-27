# 064 · Styczna do granicy dla pięciokątów

**Twierdzenie o ustalonej pseudometryce.** Stosujemy oznaczenia
z [060](../060-piec-ciagle/README.md). Jeżeli najlepszy obwód w skali $d$
wynosi $4+u$, gdzie
$$
u\ge F'(6)=\frac{115}{1444},\qquad F(x)=\frac{(x-1)^2}{4(3x+1)},
$$
to dla każdej niezgodnej podrodziny $B$ i $a_*=1/12-u$ zachodzi
$$
\boxed{\displaystyle
\sum_{C\in B}(4+u-Y_C)
\ \ge\ \sup_{x\ge2}\{xu-F(x)\}
=\frac7{36}+\frac{a_*}3-\frac43\sqrt{\frac{a_*}3}.} \tag{1}
$$
Dla każdego pakowania o wadze $\nu>0$ i $\tau=t/\nu\ge2$ wynika stąd
$$
\sum_C Y_C\le 4t+tu-
\nu\left(\frac7{36}+\frac{a_*}3-\frac43\sqrt{\frac{a_*}3}\right)
\le4t+\nu F(\tau).
$$
Wystarczy zsumować (1) z wagami pakowania i wziąć $x=\tau$.
W szczególności do obalenia H47 dla pięciokątów trzeba by znaleźć
pseudometrykę, w której **każdy** obwód jest mniejszy niż
$4+115/1444$. Dla $\tau\ge9$ granica bez dodatkowego warunku
jest już w 060.

## 1. Przedział wymagający dowodu

Ponieważ
$F(x)=x/12-7/36+4/(9(3x+1))$, maksimum przy $a_*>0$
wypada w $3x+1=2/\sqrt{3a_*}$, skąd wartość w (1).
Przy $a_*=0$ bierzemy granicę dla $x\to\infty$.
Dla $u\ge F'(9)$ wystarcza (1) z 060. Pozostaje $6\le x\le9$
i $u=F'(x)$.

Zachowujemy §§1–3 z 060 z tym nowym zakresem. W szczególności
$L=3+4/(x-1)$, $s_0=1/(2L)$ i $s_0\le s\le1/3-s_0$.
Wprowadzamy dwa przedziały $[a,b]$ dla $L$.

| $n$ | $a$ | $b$ | $H$ przy $M\ge0.2$ |
|---:|---:|---:|---:|
| 6 | $11/3$ | $19/5$ | 0.253 |
| 7 | $7/2$ | $11/3$ | 0.246 |

Mamy $n\le x$. Dla $M\le0.2$ pozostaje $H=0.2$.
W ostatniej kolumnie korzystamy z
$h_i\le s/(1-s)$ przy $s\le1/3-1/(2b)$.
Z (2) w 060 i tej samej granicy na $s$ wynika
$$
k\le0.045,\qquad M\le0.300,\qquad\delta\le0.030.
$$
Wszystkie nierówności z §4 pracy 060 dla $k,\delta,M$ na przedziale
$[a,b]$ pozostają prawdziwe. Dla $u$ używamy teraz
$v(b)\le u\le v(a)$, gdzie $v(z)=1/(2z)-3/(4z^2)$
maleje dla $z\ge3$.

## 2. Położenie punktu najlepszego cyklu

W kroku z 060, §2 dotyczącym $A=m_a$ zmieniamy parametr testu mas
na $z=3$. Przez $a$ w indeksie $m_a$ rozumiemy punkt najlepszego cyklu.
Z definicji $e_{C_*}=4k+(1+k)u$ dostajemy
$$
\delta_3=(1+k)(1/12-u),\qquad f=\sqrt{3\delta_3}<0.110.
$$
Z [036, §2, (3)](../036-dlugie-greedy/README.md) przy $z=3$
i $1-H>2f$ wynika
$$
f^2\ge [1/2-A-B']_+^2+R_{ab}.
$$
Rzeczywiście, dodatkowy składnik $m_y$ wewnątrz nawiasu
można usunąć dzięki składnikowi $(1-H)m_y$ poza nim
tak jak w 026, §2. W teście $z=3$ mamy
$\sum_{i\in C_*}h_i\le M_3+2\delta_3$.
Ponieważ $f^2+(M_3+2\delta_3)^2/8<0.2^2$ oraz
$2\cdot0.3-H>2f$, dokładnie tak jak w 060 otrzymujemy
$A\ge1/2-f>0.330$. Pozostałe testy mogą nadal korzystać
z różnych wartości $z$ i z tego samego cyklu $C_*$.
W szczególności założenia dotyczące $k,e_{C_*}$ w rozszerzeniu
testu połowy masy pozostają spełnione. Używamy lokalnego dowodu
z [036](../036-dlugie-greedy/dziewiec.md). Liczba pięciokątów
w jego §1 służy wyłącznie do uzyskania $k<3/37$
i $e_{C_*}\ge(1+81k)/20$. Tu mamy $k\le0.045$ i
$e_{C_*}=4k+(1+k)u$ z $u\ge115/1444>1/20$, co wystarcza
również przy mniej niż pięciu cyklach. Dodatkowo
$g_*\le3\delta_3<0.110^2$ oraz $e_{C_*}\le M\le0.300$ dają
$e_{C_*}+2g_*<0.3242<1/2$. Jak w 060 nie jest potrzebna
ostatnia gałąź §3 tego dowodu.

## 3. Dodatkowe przeniesienie przy blokadzie typu J

Wszystkie testy z §§3–5 w 060 działają bez innych zmian.
W pierwszym wierszu tabeli przy blokadzie typu J stosujemy
też dodatkowe wartości parametrów w §4 z [043](../043-wybor/README.md).
W cyklu blokującym używamy $w=0$ na pozycji $y$,
a na $j,j'$ przenosimy odpowiednio
$$
r\in\{0.6,0.9,1.2,1.5,1.7,1.9\},
\qquad s'\in\{0,0.2,0.4,0.6,0.8\}.
$$
Zostawiamy pary spełniające $r+s'\le a$ oraz $r+(a-1)U\le a$.
Dla tej siatki większa masa to $r$, z wyjątkiem $r=0.6,s'=0.8$,
gdzie także $s'+(a-1)U\le a$.
Niech $r_j=r,r_{j'}=s'$ oraz
$$
\beta_i=\min\{r_i,U(a-1),a-r_i\},\qquad
c_i=\beta_i-r_i(1-U+r_i),\qquad t_i=\ell_i-h_i.
$$
Po zebraniu składników z 036, §4 oraz poprawki z 043 dostajemy
dla cyklu blokującego $C$ i $\rho=R_{jj'}$
$$
M-e_C\ge -\frac{rs'}a\rho+
\sum_{i=j,j'}\left[
(r_i-U)h_i+b_i+\frac{c_i}{z_i}h_i-
\frac{r_i^2+\beta_i H}{a}t_i
\right],
\quad z_i=\begin{cases}a&c_i<0,\\ b&c_i\ge0.\end{cases}
$$
Tu $b_i=1-p_{iy}$ jak w 036. Przed zastąpieniem mianowników
przez końce przedziałów wszystkie były równe $L$.

## 4. Sprawdzenie i zakres wyniku

[Sprawdzian](sprawdz.py) korzysta z modeli i sposobu weryfikacji z 060.
Zastępuje początkowe ograniczenia według §1, zachowuje testy geometryczne
i w razie potrzeby dodaje wiersze z §3 przed połączeniem modeli
blokad. [Wagi](wagi.json.gz) dają **1490 liści w 32 drzewach**.
W każdym liściu sprawdzian potwierdza niedodatniość (4) z 060,
co prowadzi do sprzeczności z założeniem fałszywości (1).

Z katalogu głównego uruchom

    python -B -X utf8 paper/v4.0/data/064-piec-styczna/sprawdz.py

Ważne jest rozróżnienie między parametrem $x$ wyznaczonym przez
$u=F'(x)$ i ilorazem $\tau=t/\nu$. Przy $u<F'(6)$ maksimum po $x\ge6$
wypada na końcu $x=6$. Wtedy $u$ może być mniejsze niż $v(19/5)$
i w szczególności nie mamy powyższej granicy na $\delta_3$.
Sam ten dowód nie rozstrzyga H47 dla całego przedziału $6\le\tau<9$.

## 5. Co zawodzi przy stałym parametrze 7

Można próbować zastąpić badanie niższych obwodów dowodem
$\sum_{C\in B} b_C\ge7u-F(7)$ dla $u\le F'(7)$.
W tej próbie $u$ nie musi być równe $F'(7)$. Poniżej znajduje się
ograniczenie konkretnego zestawu testów. **Nie jest to przykład
dopuszczalnej pseudometryki ani kontrprzykład do H47.**

W modelu DD z 060 podstawmy $n=x=7$, $L=11/3$, $H=0.2$,
$A\in[0.330,0.331]$. W miejsce granic z warunku $u=F'(x)$
przyjmijmy
$$
1/[L(L+1)]\le u\le F'(7),\qquad k\le0.072,\quad M\le0.415.
$$
Dolna granica na $u$ wynikałaby ze ścisłego naruszenia żądanej
nierówności, bo $F(7)/7=1/[L(L+1)]$.
Granice dla $k,M$ dostajemy z $s^2\le1/8-u$ jak w 019.
Zostawmy wszystkie testy geometryczne z 060.
Dodajmy obie granice z (3) w 036 dla parametrów siatki z 060
oraz $3,L$, przy $H_0=9H/7\ge M+2\delta$.

Ustalmy nawet dokładne długości $\ell_i=0.21$ dla $i=0,1,2,3$.
Następujący punkt spełnia te nierówności
$$
\begin{gathered}
k=0.0271,\quad M=M_L,\quad\delta=0.01548,\qquad
h_0=h_1=h_2=h_3=0.0993,\\
R_{01}=R_{12}=R_{23}=0.0465,\qquad
e_{C_0}=e_{C_1}=e_{C_2}=0.152.
\end{gathered}
$$
Pozostałe zmienne mają wartość zero.
[Sprawdzenie na ułamkach](ograniczenie.py) potwierdza wszystkie
1763 nierówności oraz
$$
\mathcal C=3\cdot0.152-2M-4\delta=\frac{3589}{3300000}>0.
$$
Zatem sam ten zestaw testów dla podanych przedziałów i parametrów
nie może wykazać $\mathcal C\le0$.

## 6. Próba przedłużenia warunku styczności do 5

Także przy $u=F'(x)$ model ma ograniczenie. Ustalmy $x=n=5$,
$L=4$, $u=5/64$ i $H=0.2$. Zastosujmy do JJ z różnymi świadkami
te same testy co dla $n=6$, łącznie z §3, lecz dla przedziału
$[a,b]=[4,4]$. Nawet jeśli zachowamy dodatkowe ograniczenia
$k\le0.045$, $M\le0.3$, $\delta\le0.03$ i $A\ge0.330$,
następujący punkt przechodzi wszystkie 1826 testów
$$
\begin{gathered}
k=0.02125,\quad M=5k+(1+k)/16,\quad \delta=k-(1+k)/64,\\
h_1=h_2=0.01093,\quad \ell_1=\ell_2=0.015,\quad R_{12}=0.000123,\\
e_{C_0}=e_{C_2}=0.16455,\qquad e_{C_1}=0.02173.
\end{gathered}
$$
Na każdym świadku blokującym punkt $j$ mamy
$h_{j'}=\ell_{j'}=\rho/2=0.00532$, $b_j=0.00407$.
Inne zmienne są zerowe. Wszystkie cztery zakresy długości ustalamy
dokładnie. [Drugi test](ograniczenie.py) daje
$\mathcal C=281/3200000>0$.
Jest to przeszkoda dla tych konkretnych nierówności liniowych.
Dla całkowitego $x=5$ niezależny dowód z
[031](../031-blokady/README.md) używa dodatkowych zależności
między punktami i wyklucza rzeczywistą konfigurację JJ przy przekroczeniu
progu na liście pięciu cykli.
