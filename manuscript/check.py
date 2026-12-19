from itertools import combinations
from collections import Counter

def enumerate_sets(m, n, missing=None):

    d=m-1
    vertices=range(m+n)
    edges=list(combinations(range(m),2))+[(i,i+1) for i in range(d,d+n)]
    if missing is not None:
        edges.remove(missing)
    adj=[[] for _ in vertices]
    for x,y in edges:
        adj[x].append(y)
        adj[y].append(x)
    D=[[-1]*len(vertices) for _ in vertices]
    def visit(a,x,seen,steps):
        D[a][x]=max(D[a][x],steps)
        for y in adj[x]:
            if not seen>>y&1:
                visit(a,y,seen | (1<<y),steps+1)
    for i in vertices:
        visit(i,i,1<<i,0)
    for i in vertices:
        for j in vertices:
            assert D[i][j]==(0 if i==j else max(d,i,j) if min(i,j)<d else abs(i-j))
    allsets=(1<<len(vertices))-1
    good=[]
    for mask in range(1,allsets):
        s=[i for i in vertices if mask>>i&1]
        if all(len({D[w][i] for i in s})==len(s) for w in vertices if not mask>>w&1):
            good.append(mask)
    maximal=[s for s in good if not any(s!=t and s&t==s for t in good)]
    sizes=[bin(s).count("1") for s in maximal]
    assert min(sizes)==(2 if m==3 else n+1 if n<d else d if n==d else 3)
    assert max(sizes)==n+1
    if m == 3:
        expected = {allsets ^ 3}
        for q in range(3, n+3, 2):
            if all(q % k for k in range(2, q)):
                path = sum(1 << j for j in range(q, n+3, q))
                expected.update([path | 1, path | 2])
        assert set(maximal) == expected
    totals.update(graphs=1,subsets=allsets-1,valid=len(good),maximal=len(maximal))
    return good

if not __debug__:
    raise SystemExit("Enable assertions to compare the sets.")
totals = Counter()
for m in range(3, 8):
    for n in range(1, 10):
        reference = enumerate_sets(m, n)
        if m == 5:
            # K5 minus one edge, with either orbit of attachment vertices.
            for edge in [(0, 1), (0, 4)]:
                assert enumerate_sets(m, n, edge) == reference
print(totals)
