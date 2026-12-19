"""Reproduce finite checks for What Expansion Does Not Change.
Python 3, standard library only. No finite check is a proof about all dimensions.
"""
from itertools import product, permutations, combinations

def census(n):
    X = range(n)
    ld, racks, faithful, quandles = [], [], [], []
    for t in product(X, repeat=n*n):
        def f(a,b): return t[a*n+b]
        if not all(f(a,f(b,c)) == f(f(a,b),f(a,c))
                   for a,b,c in product(X, repeat=3)):
            continue
        ld.append(t)
        rows = [t[a*n:(a+1)*n] for a in X]
        if all(len(set(row)) == n for row in rows):
            racks.append(t)
            if len(set(rows)) == n:
                faithful.append(t)
            if all(f(a,a) == a for a in X):
                quandles.append(t)
    def canonical(t):
        return min(tuple(p[t[inv[a]*n+inv[b]]] for a,b in product(X,repeat=2))
                   for p in permutations(X)
                   for inv in [tuple(p.index(i) for i in X)])
    return ld, set(map(canonical,ld)), racks, faithful, quandles

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def conj(a): return a[:1]+neg(a[1:])
def mul(x,y):
    if len(x)==1: return (x[0]*y[0],)
    h=len(x)//2
    a,b=x[:h],x[h:]
    c,d=y[:h],y[h:]
    return add(mul(a,c),neg(mul(conj(d),b)))+add(mul(d,a),mul(b,conj(c)))
def basis(d,i): return tuple(int(j==i) for j in range(d))
def norm2(x): return sum(a*a for a in x)

def check():
    for n,expected in ((2,(9,6,2,0,1)),(3,(224,48,13,1,5))):
        lists=census(n)
        counts=tuple(map(len,lists))
        assert counts==expected
        print(f"n={n}: LD, isomorphism classes, racks, faithful racks, quandles = {counts}")
        if n==2:
            print("LD tables:", ["".join(map(str,t)) for t in lists[0]])
            print("Rack tables:", ["".join(map(str,t)) for t in lists[2]])
    # A fixed vector at each stage plus every imaginary coordinate basis unit.
    for d in (1,2,4,8,16,32):
        one=basis(d,0)
        x=tuple((j%5)-2 for j in range(d))
        assert mul(x,conj(x))==mul(conj(x),x)==tuple(norm2(x)*a for a in one)
        for i in range(1,d):
            u=basis(d,i)
            assert mul(u,u)==neg(one)
            assert mul(u,neg(u))==one
        print("Cayley–Dickson sampled identities: dimension",d)
    # Verify the paper's witness, then independently search two-term pairs.
    d=16
    e=[basis(d,i) for i in range(d)]
    witness_x, witness_y = add(e[1], e[10]), add(e[4], neg(e[15]))
    assert norm2(witness_x) == norm2(witness_y) == 2
    assert mul(witness_x, witness_y) == (0,)*d
    candidates = [add(e[i],tuple(s*a for a in e[j]))
                 for i,j in combinations(range(1,d),2) for s in (1,-1)]
    found=None
    for x in candidates:
        for y in candidates:
            if mul(x,y)==(0,)*d:
                found=(x,y)
                break
        if found:break
    assert found
    print("Nonzero zero divisors in dimension 16:",found)
    # Every proper coordinate projection of each parity class is full.
    for n in range(2,8):
        E={x for x in product((0,1),repeat=n) if sum(x)%2==0}
        O={x for x in product((0,1),repeat=n) if sum(x)%2==1}
        assert not E & O
        for k in range(n):
            for I in combinations(range(n),k):
                assert {tuple(x[i] for i in I) for x in E}=={tuple(x[i] for i in I) for x in O}==set(product((0,1),repeat=k))
    print("Parity projections checked for 2 through 7 coordinates.")
    # Exponent labels only: 0 labels group identity, not arithmetic zero.
    # C2 -> C4 is k |-> 2k; C4 inversion is k |-> -k mod 4.
    f = lambda k: 2*k
    g = lambda k: (-k)%4
    C2, C4 = range(2), range(4)
    assert len(set(map(f, C2))) == 2
    assert all(f((a+b)%2) == (f(a)+f(b))%4
               for a,b in product(C2, repeat=2))
    roots2 = {a for a in C2 if (2*a)%2 == 1}
    roots4 = {a for a in C4 if (2*a)%4 == 2}
    assert roots2 == set() and roots4 == {1,3}
    assert set(map(f,roots2)) == roots4 & set(map(f,C2))
    assert set(map(g,C4)) == set(C4)
    assert all(g((a+b)%4) == (g(a)+g(b))%4
               for a,b in product(C4, repeat=2))
    assert g(0)==0 and g(2)==2 and g(1)==3 and g(3)==1
    print("C2 inclusion, new C4 antecedents and inversion symmetry verified.")
if __name__=="__main__":
    check()
