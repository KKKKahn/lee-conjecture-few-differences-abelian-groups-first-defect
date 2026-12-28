"""Literal checks for Pirten's cyclic window examples; no large enumeration."""

def check(n, x, y):
    g = set(range(n))
    def add(s, b):
        return {(i+j) % n for i in s for j in b}
    def neg(s):
        return {(-i) % n for i in s}
    t = add(x, y)
    w = g - x - t
    assert x <= g and y <= g and (not (x & t))
    assert len(x)+len(t)+len(w) == n
    assert neg(y) == y and 0 not in y and not (add(y,y) & y)
    assert y <= add(w, neg(w))
    for s in (t, x):
        assert not any(add(s, {i}) == s for i in range(1,n))
    r = n-2*len(x)
    sig = len(t)-len(x)-len(y)+1
    assert len(x)*1000 >= 5568*r
    return n,len(x),len(y),len(t),len(w),r,sig,len(y)-len(w)-2*sig


def family(k, l):
    q = 2*l+1
    n = k*q
    x = {v for v in range(n) if 1 <= v % q < l} | {0}
    u = {v for v in range(n) if v % q == l} - {l}
    y = u | {n-v for v in u}
    row = check(n, x, y)
    assert row == (n, (l-1)*k+1, 2*k-2, (l+1)*k-1, k, 3*k-2, 1, k-4)
    return row


if __name__ == '__main__':
    print('N X M T w R sigma M-w-2sigma')
    for k,l in [(5,16),(7,17),(9,18),(27,20),(31,60),(35,60)]:
        print(*family(k,l))
