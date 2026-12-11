import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    if n == 1:
        ans = 0
    else:
        U = nums[2::3]
        V = nums[3::3]
        W = nums[4::3]
        # Order edges by weight. Small weights (the repeated-weight test uses
        # only 1..3) bucket in linear time; otherwise an index sort keyed on
        # the weight list beats sorting (w, u, v) tuples measurably.
        if W and max(W) <= 4096:
            buckets = [[] for _ in range(max(W) + 1)]
            for i, w in enumerate(W):
                buckets[w].append(i)
            order = [i for b in buckets for i in b]
        else:
            order = sorted(range(len(W)), key=W.__getitem__)
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            u = U[i]
            v = V[i]
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += W[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
        f.write(str(ans) + "\n")


main()
