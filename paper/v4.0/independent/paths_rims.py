"""Exact rational rim cell checks for 082, using the inequalities of Supplement C."""

from fractions import Fraction as Q

from triples import need
from trees import read_certificate


L = Q(7,2)
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijk"


def point_mass(s,z=L):
    return ((z+1)*s*s+1/(4*z))/(1-s*s)


def local_bounds(a,H,u,v_min,v_max,B,c,P,word):
    need(type(word) is str and word and set(word)<=set(ALPHABET), "invalid local word")
    step = (1+H)/(2*len(word))
    W = 2+Q(1,a)-u+v_max
    slope = L+1-u+v_max
    need(0<H<1 and 0<=v_min<=v_max<=2*u<4 and slope>0,"invalid local bounds")
    for pos,letter in enumerate(word):
        low,high = pos*step,(pos+1)*step
        far_lo,far_hi = max(Q(1,2),low,1-high),min(1,1+H-low)
        A = L-u+2*low/a
        slope_w = u-2*high/a
        E = max(0,(2-u+v_min)*low-u+min(far_lo*slope_w,far_hi*slope_w))
        p = Q(23+3*ALPHABET.index(letter),100)
        divisor = W-far_lo/a
        need(far_hi>=far_lo and min(A,far_hi,divisor)>0,"invalid local denominator")
        qmax = min(p/far_hi,(1/high-p/a)/divisor)
        need(qmax>=0,"negative local weight")

        def q(z):
            need(0<=z<=1,"local parameter outside [0,1]")
            return min(qmax,(1-z)/(2*L*H*high))

        for y in (Q(0),H):
            Z = (high+y)/(1+far_lo)
            denominator = B-c*high+P*y/high
            need(denominator>0,"nonpositive local denominator")
            at_y = p*(A-slope*y)+q(H)*E-1+far_lo*y/high
            at_Z = p*(A-slope*Z)+q(Z)*E
            need(min(at_y,at_Z)*denominator>=p*p,
                 f"local inequality fails on letter {pos+1}")


def global_upper(a,u,v_min,v_max,R_max,B,c):
    ratio = 2+Q(1,a)
    if c:
        x = min(u,v_max/2+B/(2*c))
        y = min(u,B*ratio/(2*c))
    else:
        x = y = u
    moment = max(0,x-v_max/2)**2+v_min*v_min/(4*ratio)-R_max
    return min(B*x-c*moment,B*y-c*y*y/ratio)


def verify_cells(root,a,s_low,s_high,O,G):
    if G<0:
        need(root=="x","negative gap interval has unexpected payload")
        return 0
    M_min,M_max = point_mass(s_low),point_mass(s_high)
    beta = Q(a+1,2*a)
    lam = 1-2*beta/L
    H = s_high/(1-s_high)
    U = (1+H)/2
    z = max(Q(2),1/(2*s_high))
    pending = [(root,Q(0),G,Q(0),M_max+beta*G/L)]
    count = 0
    while pending:
        node,R_min,R_max,v_min,v_max = pending.pop()
        v_min = max(v_min,M_min+(R_min+O-U*(G-R_min)/(1-U))/2)
        v_max = min(v_max,M_max+beta*R_max/L,point_mass(s_high,z)+beta*R_max/2)
        u = Q(1,2)+v_max/2+R_max/(1-H)
        X = max(lam*R_min,2*(M_min-v_max)+R_min)
        Y = G-R_min-(1-U)/U*(X+O)
        d = L*(M_max-v_min)+beta*R_max
        if node=="x":
            need(v_min>v_max or Y<0 or d<0,"incorrect empty-cell marker")
            continue
        need(isinstance(node,list),"invalid rim node")
        if len(node)==3:
            direction,lower,upper = node
            need(type(direction) is int and direction in (0,1),"invalid rim split")
            if direction==0:
                cut = (R_min+R_max)/2
                pending.extend(((lower,R_min,cut,v_min,v_max),(upper,cut,R_max,v_min,v_max)))
            else:
                cut = (v_min+v_max)/2
                pending.extend(((lower,R_min,R_max,v_min,cut),(upper,R_min,R_max,cut,v_max)))
            continue
        need(len(node)==4 and d>0,"invalid terminal rim cell")
        *weights,word = node
        need(all(type(w) is int and w>=0 for w in weights),"invalid rim weights")
        B,c,P = (Q(w,10**8) for w in weights)
        lhs = global_upper(a,u,v_min,v_max,R_max,B,c)+P*Y
        rhs = 1/L+(lam*R_min+O)/(2*d)
        need(lhs<=rhs,"global rim inequality fails")
        local_bounds(a,H,u,v_min,v_max,B,c,P,word)
        count += 1
    return count


def check_rims(rings=None):
    if rings is None:
        rings = read_certificate("082-piec-duze/duze.json.gz")["ring"]
    need(rings.keys()=={"2","3"},"rim size coverage")
    counts = []
    for a in (2,3):
        m = 2*a+1
        lower = Q(1,7)
        cells = 0
        for raw_end,raw_mass,root in rings[str(a)]:
            need(type(raw_end) is int and type(raw_mass) is int,"invalid rim interval data")
            upper,mass = Q(raw_end,1000),Q(raw_mass,100)
            need(lower<upper<=Q("0.28") and mass>2,"invalid rim interval")

            def threshold(s):
                return (4*m*s*s+Q(4*m-8,49))/(a*(1-s*s))

            O = min(threshold(s)-2*point_mass(s) for s in (lower,upper))
            G = mass/(mass-2)*max(m*point_mass(s,mass)/a-threshold(s) for s in (lower,upper))
            need(O>=0 and upper/(1-upper)<=Q(2,5),"invalid rim constants")
            try:
                cells += verify_cells(root,a,lower,upper,O,G)
            except ValueError as error:
                raise ValueError(f"082 rim length {m}, s in [{lower},{upper}]: {error}") from error
            lower = upper
        need(lower**2>=Q(1,8)-Q(4*m-8,49*m),"unfinished rim parameter coverage")
        counts.append(cells)
    need(sum(counts)==636,f"082 unexpected rim cell counts {counts}")
    print(f"082: {sum(counts)} rim cells ({counts[0]} for length 5, {counts[1]} for length 7)")


if __name__ == "__main__":
    check_rims()
