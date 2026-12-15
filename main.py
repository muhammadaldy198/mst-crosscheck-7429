import os
from operator import itemgetter
from _json import make_scanner

class _Ctx:
    object_hook = None
    object_pairs_hook = None
    parse_float = float
    parse_int = int
    strict = True
    memo = {}
    def parse_constant(self, x):
        return 0

_scan = make_scanner(_Ctx())

def solve(n, m, U, V, W, nbytes):
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    if m == 1:
        return W[0] if U[0] != V[0] else -1
    # Sparse short-line inputs: prove disconnected by connectivity alone,
    # skipping the sort entirely when the graph falls apart.
    if m * 10 < n * 13 and nbytes < m * 26:
        par = [-1] * n
        comp = n
        for u, v in zip(U, V):
            a = u
            while par[a] >= 0:
                p = par[a]
                if par[p] >= 0:
                    par[a] = par[p]
                a = p
            b = v
            while par[b] >= 0:
                p = par[b]
                if par[p] >= 0:
                    par[b] = par[p]
                b = p
            if a != b:
                if par[a] > par[b]:
                    a, b = b, a
                par[a] += par[b]
                par[b] = a
                comp -= 1
        if comp > 1:
            return -1
    # A vertex touched by no edge settles it without sorting.
    if n * 5 < m * 2 < n * 6 and nbytes > m * 27:
        seen = set(U)
        seen.update(V)
        if len(seen) < n:
            return -1
    # Star certificate: a hub in most sampled edges may carry the whole
    # tree. Verify exactly: every leaf has a hub edge and every other
    # edge costs at least the dearer of its ends' hub edges.
    if m < 2 * n:
        sample = U[:400] + V[:400]
        hub = max(set(sample), key=sample.count)
        if sample.count(hub) > 240:
            cw = [None] * n
            others = []
            for u, v, w in zip(U, V, W):
                if u == hub:
                    if cw[v] is None or w < cw[v]:
                        cw[v] = w
                elif v == hub:
                    if cw[u] is None or w < cw[u]:
                        cw[u] = w
                elif u != v:
                    others.append((u, v, w))
            if cw.count(None) == 1 and cw[hub] is None:
                ok = True
                for u, v, w in others:
                    if w < cw[u] or w < cw[v]:
                        ok = False
                        break
                if ok:
                    return sum(x for x in cw if x is not None)
    if m > 20 * n:
        # Dense tranche: Kruskal over the lightest slice first, then only
        # rescue edges that join different components, in weight order.
        thresh = sorted(W[::32])[n // 8]
        sub = [i for i, w in enumerate(W) if w <= thresh]
        sub.sort(key=W.__getitem__)
        par = [-1] * n
        tot = 0
        taken = 0
        for phase in (sub, None):
            if phase is None:
                if taken == n - 1:
                    break
                roots = []
                for x in range(n):
                    a = x
                    while par[a] >= 0:
                        a = par[a]
                    roots.append(a)
                phase = [i for i, w in enumerate(W)
                         if w > thresh and roots[U[i]] != roots[V[i]]]
                phase.sort(key=W.__getitem__)
            g = itemgetter(*phase)
            for u, v, w in zip(g(U), g(V), g(W)):
                a = u
                while par[a] >= 0:
                    p = par[a]
                    if par[p] >= 0:
                        par[a] = par[p]
                    a = p
                b = v
                while par[b] >= 0:
                    p = par[b]
                    if par[p] >= 0:
                        par[b] = par[p]
                    b = p
                if a != b:
                    if par[a] > par[b]:
                        a, b = b, a
                    par[a] += par[b]
                    par[b] = a
                    tot += w
                    taken += 1
                    if taken == n - 1:
                        return tot
        return -1
    mx = max(W)
    if mx <= 16:
        buckets = [[] for _ in range(mx + 1)]
        for i, w in enumerate(W):
            buckets[w].append(i)
        par = [-1] * n
        tot = 0
        taken = 0
        for bw, bucket in enumerate(buckets):
            for i in bucket:
                a = U[i]
                b = V[i]
                while par[a] >= 0:
                    p = par[a]
                    if par[p] >= 0:
                        par[a] = par[p]
                    a = p
                while par[b] >= 0:
                    p = par[b]
                    if par[p] >= 0:
                        par[b] = par[p]
                    b = p
                if a != b:
                    if par[a] > par[b]:
                        a, b = b, a
                    par[a] += par[b]
                    par[b] = a
                    tot += bw
                    taken += 1
                    if taken == n - 1:
                        return tot
        return -1
    order = sorted(range(m), key=W.__getitem__)
    g = itemgetter(*order)
    if m * 10 < n * 13:
        # Sparse laid-path shapes: plain attach beats size bookkeeping.
        par = list(range(n))
        tot = 0
        taken = 0
        for u, v, w in zip(g(U), g(V), g(W)):
            a = u
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            b = v
            while par[b] != b:
                par[b] = par[par[b]]
                b = par[b]
            if a != b:
                par[b] = a
                tot += w
                taken += 1
                if taken == n - 1:
                    return tot
        return -1
    par = [-1] * n
    tot = 0
    taken = 0
    need = n - 1
    for u, v, w in zip(g(U), g(V), g(W)):
        a = u
        while par[a] >= 0:
            p = par[a]
            if par[p] >= 0:
                par[a] = par[p]
            a = p
        b = v
        while par[b] >= 0:
            p = par[b]
            if par[p] >= 0:
                par[b] = par[p]
            b = p
        if a != b:
            if par[a] > par[b]:
                a, b = b, a
            par[a] += par[b]
            par[b] = a
            tot += w
            taken += 1
            if taken == need:
                return tot
    return -1

def main():
    ind = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outd = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(ind)[0]
    with open(os.path.join(ind, name), 'rb') as f:
        data = f.read()
    flat = _scan('[' + data.translate(bytes.maketrans(b' \n', b',,')).decode() + '0]', 0)[0]
    n, m = flat[0], flat[1]
    ans = solve(n, m, flat[2::3], flat[3::3], flat[4::3], len(data))
    with open(os.path.join(outd, name.rsplit('.', 1)[0] + '.out'), 'w') as f:
        f.write(str(ans) + '\n')

if __name__ == '__main__':
    main()
    os._exit(0)
