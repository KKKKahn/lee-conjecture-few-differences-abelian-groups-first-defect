"""All-partial branch of P7, keeping a possible zero-label defect."""
from itertools import combinations_with_replacement, combinations


def cases():
    for h in range(2, 7):
        for u in range(3):
            b = h+u
            for s in range(3, b+1):
                r = s*h-b
                if r < 6:
                    continue
                for c in combinations_with_replacement(range(1,h), s):
                    if sum(c) != b:
                        continue
                    zero = min(c) if 2*min(c) >= h else 0
                    cap = zero+2*sum(min(i,j) for i,j in combinations(c,2) if i+j>=h)
                    if cap >= 2*b-2:
                        yield h,u,s,r,c,cap


if __name__ == '__main__':
    rows = list(cases())
    print(rows)
    assert rows == [(4,2,3,6,(2,2,2),14)]
