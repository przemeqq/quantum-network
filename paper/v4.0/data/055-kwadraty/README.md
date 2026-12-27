# 055 · Kwadraty w przedziale przejściowym

Używamy oznaczeń z [053, §1–3](../053-mala-srednica/parzyste-duze-s/README.md).
Graf ma ustalony rozkład na $t\ge1$ kwadratów. Niech $\nu>0$ oznacza wagę
ułamkowego pakowania niedwudzielnych podrodzin, $z=2t/\nu-2\ge2$,
$D=\max d=1-s^2$, $a=1/(2s)$.

**Lemat.** Zachodzi
$$
\sum_{e\in E(G)}d(e)\le 4t-2\nu+\frac{\nu^2}{4t-4\nu}
$$
w każdym z dwóch poniższych zakresów.

| $s$ | $z$ |
|---|---|
| $[0{,}277,\ 0{,}287]$ | $[2,\ 2{,}05]$ |
| $[0{,}2831,\ 0{,}287]$ | $[2,\ 2{,}10]$ |

Wszystkie liczby dziesiętne w dowodzie są dokładne.

## 1. Jedna prosta dla obu zakresów

Przyjmijmy jak w 053
$$
f_a(v)=(v-a)_+^2/v,\qquad c(a)=4a^2-2a-2,\qquad
\phi_a(v)=\min(f_a(v),c(a)),\qquad B=f_a(2)/2.
$$
W minimalnej niedwudzielnej podrodzinie $m$ kwadratów możemy wybrać
dwa rozłączne krawędziowo cykle nieparzyste o długościach najwyżej
$2m-1$ i $2m+1$. Jak w 053 wystarczy dla całkowitych $m\ge2$ pokazać
$$
\frac{\phi_a(m-1)+\phi_a(m)}2\le B+2r(m-2),\qquad
B+r(z-2)\le f_a(z),\quad r=197/500. \tag{1}
$$
Rzeczywiście, średni rozmiar minimalnej podrodziny ważonej wagą
pakowania wynosi najwyżej $t/\nu=(z+2)/2$.
Stąd $\mathbb E\phi_a(k)\le B+r(z-2)\le f_a(z)$, czyli warunek
(1) z §1 notatki 053.

Piszemy $a_0=500/287,\ a_1=500/277$, więc $a_0\le a\le a_1$.
Dla $m=2$ pierwsze oszacowanie jest natychmiastowe.
Dla $3\le m\le9$ stosujemy $\phi_a\le f_a$. Po odjęciu $B$ i podzieleniu
przez $2(m-2)$ wystarcza
$$
A_m(a)=\frac{2m-3-2a+(1/(m-1)+1/m-1/2)a^2}{4(m-2)}\le r .
$$
Funkcja maleje w $a$, gdyż współczynnik kwadratu w liczniku jest
najwyżej $1/3$, a $a<2$. Sprawdzamy siedem wartości $A_m(a_0)$.

Przy $m=10,11$ oprócz tego samego ograniczenia mamy jeszcze
$$
B_m(a)=\frac{f_a(m-1)+c(a)-f_a(2)}{4(m-2)}
=\frac{m-5-2a+(7/2+1/(m-1))a^2}{4(m-2)}.
$$
Ta funkcja rośnie. Dla $m=10$ stosujemy $B_{10}$ do $a=1{,}7542$
włącznie i $A_{10}$ od tej samej wartości. Obie wartości w punkcie
podziału są mniejsze od $r$. Dla $m=11$ wystarcza $B_{11}(a_1)<r$.
Dla $m\ge12$ mamy $c(a)\le c(a_1)<20r$. Dowodzi to pierwszej
nierówności w (1).

## 2. Druga nierówność

Na obu prostokątach różnica
$$
f_a(z)-B-r(z-2)
$$
maleje zarówno w $a$, jak i w $z$. Pochodna po $a$ jest równa
$-1+a(2/z-1/2)<0$, a po $z$ jest równa
$1-a^2/z^2-r\le1-a_0^2/(2{,}10)^2-r<0$.
Wystarczy sprawdzić rogi
$(a,z)=(500/277,41/20)$ i $(5000/2831,21/10)$.
W obu różnica jest dodatnia. [Sprawdzian](sprawdz.py) wykonuje
wszystkie porównania na ułamkach.
