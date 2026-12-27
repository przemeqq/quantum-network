from fractions import Fraction as Q
CODES="""
50:0:23488
x x 60:0:28701 y 70:0:28537 x 60:0:34816 70:0:33294 x y 80:0:31604 x y 70:2267:36867 70:4306:39262 y 80:624:34452 84:244:34050 y x y 90:0:25093 80:3579:37324 y 90:0:30574 90:1107:33958 x y 90:0:31689 x 90:0:32076 92:4:33263 y x 90:1311:34483 95:183:33272 x y 90:2700:36106 90:4074:37714 y 90:5351:38916 100:0:33793
x y x y x y 50:0:31675 * y 50:1830:37983 50:3454:39902 * y x y 60:1624:37231 x 50:6423:43082 50:9399:46267 y x 60:4511:40317 y 70:0:34741 50:13681:50662 x 50:12382:49456 70:3531:38972 x y x 50:8019:44966 50:11011:48168 * y x 50:14009:51375 50:17014:54587 x 50:15592:53239 50:18612:56468 * y x y x y x y 70:2745:37736 50:16660:53844 y 70:5559:40735 70:6797:42190 x 70:6374:42005 80:3189:38067 y y x 80:1727:36045 90:0:31200 80:5916:40658 94:133:34024 x y 90:233:34703 70:13879:50512 y 80:11509:47219 50:30759:69432 y x y y x 90:427:34031 95:0:32902 90:4760:38811 x 90:5302:39744 90:8019:42627 y x y 100:0:32900 90:7450:41664 y 100:1440:36318 90:10145:45111 x 90:10739:45900 100:7026:43610 x y 80:17142:53205 50:36869:75941 y 80:22794:59230 50:43002:82467 x y x y 50:26256:64801 * y 50:32372:71325 50:33938:73162 * y x 50:40110:79737 50:46305:86330 50:49412:89962
"""
L=Q(7,2)
H=Q(1,6)
E=Q(4,49)
U=Q(7,12)
q=Q(6,5)
types=((2,Q(5,4),Q(1,20)),(3,Q(3,2),Q(21,200)))
def mass(z,k,m,o):
    return min(m,max(Q(0),Q(k,2)*(L*(z-o/2)-1)))
def test(f,l,r):
    a0=f(l)
    a2=f(r)
    a1=2*f((l+r)/2)-(a0+a2)/2
    assert a0>=0 and a2>=0 and (a1>=0 or a1*a1<=a0*a2),(l,r,a0,a1,a2)
def knots(k,m,o):
    return {Q(0),Q(1),Q(17,50),1-E,1-H,1/L+o/2,(1+2*m/k)/L+o/2}
def test_side(x,y,p,h,d):
    assert d>=0
    for k,m,o in types:
        points=sorted(knots(k,m,o)|{y/(L+x)})
        for l,r in zip(points,points[1:]):
            eta=H if r<=Q(17,50) else E
            def score(z):
                b=mass(z,k,m,o)
                t=max(Q(0),((L+x)*z-y)/2)
                val=1-(1+x)*z-h+p*t*(t+q*h)/L+d*(z*z/E+1-z)
                loss=min(1,z+eta)-2*b*(z-(1+b/k)/L)+o*b
                return val, val-loss
            for i in [0,1]:
                test(lambda z:score(z)[i],l,r)
def walk(tree,a,b,c,d):
    label=next(tree)
    if label=="*":
        assert b<=c
        return 0
    if label=="x":
        m=(a+b)/2
        return walk(tree,a,m,c,d)+walk(tree,m,b,c,d)
    if label=="y":
        m=(c+d)/2
        return walk(tree,a,b,c,m)+walk(tree,a,b,m,d)
    p,d0,d1=map(int,label.split(":"))
    p=Q(p,100)
    assert 0<=p<=1
    R=a*max(Q(0),c-H)+c*max(Q(0),a-H)
    for h,v in [(0,d0),(H,d1)]:
        top=(L-1-q)/L*(R+q*h)
        e=Q(v,10**6)
        test_side(b,d,p,h,e)
        test_side(d,b,1-p,h,top-e)
    return 1
def check_extra():
    for k,m,o in types:
        nodes=sorted(knots(k,m,o))
        for l,r in zip(nodes,nodes[1:]):
            eta=H if r<=Q(17,50) else E
            def g(z):
                return (1-U)*z+max(Q(0),1-z-eta)
            test(lambda z:3*g(z)-(2-z),l,r)
            test(lambda z:Q(9,100)*(z*z/E+1-z)-mass(z,k,m,o)/m+g(z),l,r)
if __name__=="__main__":
    check_extra()
    tree=iter(CODES.split())
    n=sum(walk(tree,*box) for box in [(Q(0),H,Q(0),H),(H,U,Q(0),H),(H,U,H,U)])
    assert next(tree,None) is None
    print("OK",n)
