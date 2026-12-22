def simplex(c, A, b):
    m, n = len(A), len(c)

    T = [A[j][:] + [1 if k == j else 0 for k in range(m)] + [b[j]] for j in range(m)]
    z = c[:] + [0] * m + [0]

    basis = [n + j for j in range(m)]

    while True:
        i = max(range(n+m), key= lambda k: z[k])
        if z[i] <= 0:
            break

        rows = [j for j in range(m) if T[j][i] > 0]

        if not rows:
            raise ValueError("Unbounded")
        r = min(rows, key=lambda j: T[j][-1] / T[j][i])

        p = T[r][i]
        T[r] = [v / p for v in T[r]]
        for j in range(m):
            if j != r and T[j][i] != 0:
                f = T[j][i]
                T[j] = [a - f * t for a, t in zip(T[j], T[r])]

            f = z[i]
            z = [a - f * t for a, t in zip(z, T[r])]

    x = [0] * n
    for j, k in enumerate(basis):
        if k < n:
            x[k] = T[j][-1]
    return x, -z[-1]