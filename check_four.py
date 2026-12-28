"""Finite proof check for equality w=4. Python 3, no dependencies."""
from itertools import combinations, product
from math import gcd
from collections import Counter


def sub(a, b):
    return tuple(i-j for i, j in zip(a, b))


def cross(a, b):
    i, j, k = a
    x, y, z = b
    return (j*z-k*y, k*x-i*z, i*y-j*x)


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def odd(k):
    return k // (k & -k)


def primitive(v):
    d = gcd(*v)
    if next(x for x in v if x) < 0:
        d = -d
    return tuple(x//d for x in v)


def all_models():
    zero = (0,0,0)
    w = [zero, (1,0,0), (0,1,0), (0,0,1)]
    y = {sub(u,v) for i,u in enumerate(w) for j,v in enumerate(w) if i//2 != j//2}
    ball = set(w)
    for _ in range(2):
        ball.update({sub(u,v) for u in ball for v in y})
    rel = sorted({sub(v,u) for u,v in combinations(sorted(ball),2)})
    assert (len(ball),len(rel)) == (72,220)
    # Rank zero, packed free coordinates. No carries in a relation of length <= 6.
    yield 0, (1,100,10000), 1, zero
    for p in rel:
        r = primitive(p)
        # A packed linear functional representing r cross x on this finite ball.
        n = cross((1,1000,1000000), r)
        m = odd(gcd(*p))
        for k in range(m):
            # r is primitive, so k is attainable, including k=0.
            a = next(c for c in product(range(m), repeat=3) if dot(r,c)%m == k)
            yield 1,n,m,a
    free_seen = set()
    for p,q in combinations(rel,2):
        v = cross(p,q)
        if v == zero:
            continue
        n = primitive(v)
        m = odd(gcd(*v))
        if m == 1:
            if n not in free_seen:
                free_seen.add(n)
                yield 2,n,1,zero
            continue
        for c in product(range(m), repeat=3):
            if not (dot(p,c)%m or dot(q,c)%m):
                yield 2,n,m,c


def cover(edges, cost, budget):
    if budget < 0:
        return False
    if not edges:
        return True
    return any(cover([e for e in edges if v not in e], cost, budget-cost[v])
               for v in edges[0])


def test(n,m,c):
    def add(a,b):
        return (a[0]+b[0], (a[1]+b[1])%m)
    def diff(a,b):
        return (a[0]-b[0], (a[1]-b[1])%m)
    def plus(a,b):
        return {add(i,j) for i in a for j in b}
    w = [(0,0)] + list(zip(n,c))
    y = {diff(u,v) for i,u in enumerate(w) for j,v in enumerate(w) if i//2 != j//2}
    w = set(w)
    if len(w)!=4 or len(y)!=8 or (0,0) in y or y & plus(y,y):
        return 'invalid'
    t = plus(w,y)-w
    inside = [sum(add(x,d) in t for x in t) for d in y]
    if max(inside)>6:
        return 'color'
    assert sum(inside)%2 == 0
    budget = 24-sum(inside)//2
    costs = Counter(add(x,d) for x in t for d in y)
    p = set(costs)-t-w
    edges = [(x,z) for x in sorted(p) for d in sorted(y) if (z:=add(x,d)) in p and x<z]
    if not cover(edges,costs,budget):
        return 'cover'
    return 'left'


if __name__ == '__main__':
    stats = Counter()
    for rank,n,m,c in all_models():
        result = test(n,m,c)
        stats[rank,result] += 1
        if result == 'left' and stats[rank,result] <= 5:
            print('left',rank,n,m,c)
    print(sorted(stats.items()))
    assert not sum(stats[r,'left'] for r in range(3))
