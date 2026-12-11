import os

name = os.listdir('/input')[0]
data = open('/input/' + name, 'rb').read()
a = list(map(int, data.split()))
n = a[0]
if n == 1:
    answer = 0
elif a[1] < n - 1:
    answer = -1
else:
    # Pack each edge into one int (w << 32 | u << 16 | v; u, v < 50000 < 2**16)
    # so the sort compares plain ints and loops (u == v) are dropped by Kruskal
    # itself, since both ends find the same root.
    edges = [w << 32 | u << 16 | v
             for u, v, w in zip(a[2::3], a[3::3], a[4::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        ru = (e >> 16) & 65535
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = e & 65535
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                break
    answer = total if taken == need else -1
open('/output/' + name[:-2] + 'out', 'w').write(str(answer) + '\n')
