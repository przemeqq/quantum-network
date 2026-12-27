# 043 · Dalsze przypadki wyboru zachłannego

**Twierdzenie.** Dla $t=10,11$ maksimum $\kappa_{\rm P}$ dla grafu
prostego z niezgodnym rozkładem na $t$ rozłącznych krawędziowo
pięciokątów wynosi
$$
T=4t+\frac{(t-1)^2}{4(3t+1)}.
$$
W klasie grafów spójnych wynik jest ten sam. Dolną granicę daje
[005](../005-nieparzyste/pieciokaty.md).

Stosujemy [dowód 036](../036-dlugie-greedy/README.md) z jego oznaczeniami.
Uzupełniamy go o kilka nierówności i nowy zestaw
[certyfikatów](wagi.json.gz). [Sprawdzian](sprawdz.py) używa wyłącznie
standardowej biblioteki Pythona i kodu z 036.

## 1. Stałe i wspólny punkt

Załóżmy przekroczenie $T$. Poniższe nierówności obowiązują dla $9\le t\le11$.
Z [019, §1](../019-piec/README.md) mamy
$1-D<1/8-1/[L(L+1)]\le1/8-4/63$.
Zatem $k=1/D-1<0.066$ i $h_i\le\sqrt{1-D}/(1-\sqrt{1-D})<0.330$.
Podstawiając górną granicę na $1-D$ w $M$ i następnie $L=3.5$,
dostajemy $M<0.372$. Przy tej granicy na $1-D$ funkcja $M$ rośnie w $L$.

Do przenoszenia masy korzystamy z [rozszerzenia 024](../036-dlugie-greedy/dziewiec.md).
W (1) z 036 zmieniamy tylko trzy powyższe stałe.
W 036 przyjmujemy dalej $H=0.226$ dla $M\le0.226$,
a $H=0.330$ dla $M\ge0.226$. W (3) z 036 potrzebujemy
$H_0\ge M+2\delta$. Wystarczy odpowiednio $11H/9$ albo $0.455$,
bo $\delta\le M/t$.

Jak w §1 z 036 mamy cztery warianty DD, DJ, DY i DY1. Dla par
01, 12 i w DD również 23 używamy następującego uproszczenia.
Poza DY1 przy wspólnym końcu dwóch kolejnych par rozważamy dwa
wystąpienia $(C,j)$, po jednym z każdego cyklu. Punkt $j$ jest jego
sąsiadem po krawędzi dwubarwnej. Maksymalizujemy $x_j=[\xi_j-b_j]_+$
po tych wystąpieniach, licząc $b_j=1-p_{jy}$ z punktem $y$
z cyklu pochodzenia danego wystąpienia. W obu parach bierzemy ten sam
maksymalny wynik i odpowiadające mu $\ell_j,h_j$, z regułą zerowania
z §3 w 036. Górna granica na $e_C$ może tylko wzrosnąć.
Używamy wyłącznie nierówności z §3 w 036 po wyeliminowaniu $b_j$.
Nie przenosimy punktu $y$ między cyklami.
W szczególności test przeniesienia masy na $j$ wymaga tylko znajomości
jego odległości od wspólnego końca i od końców średnicy.
W DY1 zachowujemy oba punkty z ich własnych cykli, ale w teście pary 01
przy granicy $\eta\le h_j$ przenosimy też osobno masę na sąsiada punktu 1
z pary 12. W teście z drugą granicą na $\eta$ przy każdej parze
oprócz $z=L$ stosujemy $z=3$.

## 2. Przeniesienie do obu końców pary

Dla punktów $i,d$ tej samej barwy i $R=\ell_i+\ell_d-p_{id}$ mamy
$$
\begin{gathered}
c_z(r)=r\left(1+r+\frac18\left(1-\frac{2(1+r)}z\right)^2\right),\\
z\delta_z\ge z(r h_i+s h_d)-c_z(r)\ell_i-c_z(s)\ell_d-rsR,
\qquad r,s\ge0,\quad r+s\le (z-2)/2. \tag{1}
\end{gathered}
$$
Sprawdzian stosuje tę nierówność dla tych samych $z$ co testy punktowe
w 036, przy $r+s=(z-2)/2$ i $r/(r+s)\in\{1/4,1/2,3/4\}$.

Rozważmy najlepszy cykl $C_*$ i jego sumę odległości $B(x)$ z 024.
Dla składnika $zrh_i-c_z(r)\ell_i\le0$ pomijamy przeniesienie do $i$.
Po pominięciu składnika i kosztu $-rsR$ prawa strona nie maleje.
Analogicznie dla $d$. W pozostałych przypadkach $r>0$ i
$h_i>(1+r)\ell_i/z$.

W dowodzie zmiany wiersza w [024](../024-polowa/README.md) z poprawkami
z [036](../036-dlugie-greedy/dziewiec.md) bierzemy $a=2$.
Przy tej samej stronie co krawędź jednobarwna $C_*$ mamy bezwarunkowo
$B(i)-B(P_i)\ge 2h_i-\ell_i-2g_*$.
Po drugiej stronie jedyne użycie warunku $h_i\ge\ell_i/2$ pojawia się
w (7) z 024. Przy $S_*<1/2$, gdzie $S_*$ oznacza sumę bliższych
odległości obu końców krawędzi jednobarwnej $C_*$, może pozostać
dodatni składnik błędu. Ze wzorów (6)–(7) w 024 wynosi on najwyżej
$$
(1-2S_*)[S_*\ell_i-h_i]_+
\le \frac18\left(1-\frac{2(1+r)}z\right)^2\ell_i .
$$
Ostatni krok to maksimum paraboli na $[(1+r)/z,1/2]$. Dalszy rachunek
z (8) w 024 przechodzi po zachowaniu tego błędu.

W teście najlepszej piątki z dodatkowymi masami $z-2$ na końcach
średnicy przenosimy z bliższego końca $r$ do $i$ i $s$ do $d$.
Wyraz mieszany wynosi $rs(p_{id}-\ell_i-\ell_d)=-rsR$.
Zapas przed przeniesieniem nie przekracza $z\delta_z-(z-2)g_*$,
a łączny koszt składników $2g_*$ wynosi $2(r+s)g_*\le(z-2)g_*$.
Po uwzględnieniu powyższego błędu i kosztów kwadratowych
$r^2\ell_i+s^2\ell_d$ dostajemy (1).

## 3. Dodatkowe testy przy parze

Niech $P$ będzie stroną $i,d$ i $R=R_{id}$.

**Nierówne masy.** Na $i,d,P,Q$ umieszczamy odpowiednio
$A,B,K-2+u,K-u$ z $A+B=2$. Łączna masa wynosi $2K$.
Nieujemność zapasu energii po rozwinięciu daje
$$
K^2 k+u^2-(K-u)(Ah_i+Bh_d)+ABR
-A(2u-A)\ell_i-B(2u-B)\ell_d\ge0 .
$$
Stosujemy $A=1,1.1,0.9,0.7,1.3$, $K=3,3.5,4,4.5$
oraz $u=0.15,0.25,0.35,0.45,0.55,0.65$.

**Trzeci punkt w DD.** Dla $o\in\{0,1,2,3\}$ poza parą $i,d$
piszemy $X=\ell_i$, $Y=\ell_d$, $b=\max(X,Y)>0$.
Z Ptolemeusza i trójkąta mamy
$$
b(p_{io}+p_{do})
\ge Yp_{io}+Xp_{do}+|X-Y|(\ell_o-b)
\ge \ell_o(X+Y-R)+|X-Y|(\ell_o-b).
$$
Na przykład dla $b=Y$ w pierwszym kroku używamy $p_{do}\ge\ell_o-Y$.
Dla $G$ z (7) w 036 przenosimy $r$ z $P$ do $o$.
Przyrost energii jest co najwyżej $G$ i wynosi
$$
r\big((z+w)h_o-(1+2w+r)\ell_o+p_{io}+p_{do}-X-Y\big).
$$
Zatem
$$
G\ge r\big((z+w)h_o+(1-2w-r)\ell_o-X-Y-|X-Y|-\ell_oR/b\big).
$$
W przedziałach $\ell_v\in[l_v,u_v]$ bierzemy
$|X-Y|\le\max(u_i-l_d,u_d-l_i)$ i
$\ell_o/b\le u_o/\max(l_i,l_d)$ przy dodatnim mianowniku.
Stosujemy $z=3,3.5$, $w=0,0.15$ oraz $r=0.2,0.45$.

**Odległości od punktu najlepszego cyklu.**
W oznaczeniach (4) z 036 niech
$E=(z/r+8/(3(z-2)))\delta_z$.
Przed podstawieniem przedziałów w (5) z 036 wstawiamy
$\overline T_v=(1+r)\ell_v-zh_v+E$ do nierówności
$p_{aP}R\ge X(2Y-T_d)-YT_i$. Dodajemy
$rR\ge r(2XY-Xh_d-Yh_i)$. Przy $A_0$ oznaczającym dolną granicę
na $m_a$ otrzymujemy
$$
(1-A_0+H/2+r)R\ge (z-r)(l_i h_d+l_d h_i)-(u_i+u_d)E.
$$

## 4. Lepsza granica dla trzeciego cyklu w DJ i DY

Prawą stronę nierówności na $M-e_{C_2}$ z §4 w 036 oznaczmy $F$.
Przy tych samych trójkach $u,v,w$ zachodzi również
$$
M-e_{C_2}\ge F+\sum_{j\in\{j_1,j_2\}}\frac{\beta_j}L (h_j-H t_j),
\qquad \beta_j=\min(r_j,U(L-1-w),L-r_j).
$$
Tutaj $r_{j_1}=u,r_{j_2}=v$, a $j_1,j_2$ oznaczają dwie pozycje
obok krawędzi jednobarwnej w $C_2$.

Istotnie, rozpatrzmy pierwszą pozycję $j$ obok $c$, pisząc
$X=\ell_c$, $Y=\ell_d$. W rozwinięciu w [023, §4](../023-koszty/README.md)
na $r_j-\beta_j$ jednostkach przeniesionej masy nadal bierzemy
$\eta_j=w_d+w_j-1-p_{dj}\le h_j$. Na pozostałych $\beta_j$
jednostkach korzystamy z $\eta_j\le Yh_j+H t_j$.
Robimy to samo dla drugiej pozycji po zamianie stron.
W składniku $(L-1-w)R_{cd}$ zachowujemy dolną granicę
$R_{cd}\ge Y\xi_{j_1}+X\xi_{j_2}$ z (6) w 036.
Współczynnik przy $\xi_j$ jest wówczas niedodatni, bo
$r_j+(L-1-w)Y\le L$ dla użytych parametrów.
Po podstawieniu $\xi_j\le Xh_j$ wystarczy zauważyć, że
$$
(L-r_j-(L-1-w)Y)X+\beta_jY\le (L-r_j)U.
$$
Lewa strona rośnie z $X$, a po podstawieniu $X=U$
współczynnik przy $Y$ jest niedodatni z definicji $\beta_j$.
Po zebraniu składników otrzymujemy podaną poprawkę.

## 5. Sprawdzenie

Używamy formatu i rachunku końcowego z §5 w 036.
Wspólny sąsiad z §1 występuje pod indeksem przypisanym mu przy
pierwszej parze. Zwolnione współrzędne możemy wyzerować.
[Skrypt](sprawdz.py) odtwarza nierówności na każdym przedziale
i korzysta z metod `run` i `verify` w 036.
W **7370 liściach 48 drzew** wykazuje na ułamkach
$\mathcal C\le0$, wbrew (2) z 036. Kończy to dowód.

Z katalogu głównego uruchom

    python -B -X utf8 paper/v4.0/data/043-wybor/sprawdz.py
