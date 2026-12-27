# Dziewięć pięciokątów

**Twierdzenie.** Dla $t=9$ maksimum z [043](README.md) wynosi
$T(9)=36+4/7$. W klasie grafów spójnych wynik jest ten sam.

Wszystkie stałe i nierówności z [043](README.md) obowiązują dla $t=9$.
Stosujemy ten sam dowód, dodając jeden test masy w przypadkach DJ i DY1.
Test korzysta z obu krawędzi jednobarwnych $01$ i $12$.
Oznaczmy bliższy koniec średnicy wszystkich trzech punktów przez $P$,
a drugi przez $Q$.

Przy parze 01 bierzemy punkt sąsiedni $j$ z [043, §1](README.md).
Oznaczmy przez $a$ koniec, przy którym go używamy, a przez $b$
drugi koniec 01. Jak w 043 w przypadku DY1 przy punkcie 1 możemy też
użyć sąsiada z cyklu o krawędzi 12.
W oznaczeniach [036, §3](../036-dlugie-greedy/README.md)
przy rzeczywistym punkcie $j$ mamy $x_j\le p_{aj}-w_a$.

Zaczynamy od jednostkowych mas na 0 i 1 oraz mas
$z-1-w,z+w$ na $P,Q$. Niech $G$ będzie zapasem z (7) w 036.
Przenosimy $r$ z $P$ do 2 i $s$ z $Q$ do $j$.
Przy zakresach $\ell_i\in[l_i,u_i]$ mamy
$$
\begin{aligned}
A&=r\big((z+w)h_2-(1+2w+r)\ell_2-R_{12}\big),\\
B&=s\big((z-w-u_b+H)h_j+x_j+(2w-s-H)\ell_j\big),\\
G&\ge A+B-rs u_2\ell_j. \tag{1}
\end{aligned}
$$

Istotnie, po pierwszym przeniesieniu przyrost wynosi
$$
r\big((z+w)h_2-(1+2w+r)\ell_2+p_{02}+p_{12}-\ell_0-\ell_1\big).
$$
Z trójkąta $p_{02}\ge\ell_0-\ell_2$ oraz z definicji
$p_{12}=\ell_1+\ell_2-R_{12}$ wynika dolna granica $A$.
Drugie przeniesienie liczone osobno daje przyrost co najmniej $B$
z §3 w 036. Wyraz mieszany wynosi
$-rs(w_2+w_j-1-p_{2j})$. Z [024, (6)](../024-polowa/README.md)
jest on co najmniej $-rs\ell_2\ell_j\ge-rs u_2\ell_j$.
Przy wyzerowanym sąsiedzie drugie przeniesienie pomijamy,
a (1) sprowadza się do $G\ge A$.

Używamy $z=3,L$, $w=0.1,0.15,0.2$, $r=0.65,1.05$ i $s=1.5$.
Masy na $P,Q$ pozostają nieujemne.
[Sprawdzian](sprawdz_dziewiec.py) odtwarza wszystkie nierówności
z 043 i dodatkowe wiersze (1). [Certyfikaty](wagi9.json.gz)
w **9614 liściach 24 drzew** wykazują na ułamkach
$\mathcal C\le0$, wbrew (2) z 036. Osiągalność jak w 043.

Z katalogu głównego uruchom

    python -B -X utf8 paper/v4.0/data/043-wybor/sprawdz_dziewiec.py
