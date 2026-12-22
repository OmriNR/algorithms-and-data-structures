def min_cost_path(grid, target_i, target_j):
    m = len(grid[0])

    parent_R = [[None] * m for _ in range(target_i + 1)]
    parent_L = [[None] * m for _ in range(target_i + 1)]
    best_dir = [['R'] * m for _ in range(target_i + 1)]

    dp = [0] * m
    dp[0] = grid[0][0]
    for c in range(1, m):
        dp[c] = dp[c - 1] + grid[0][c]
        parent_R[0][c] = (0, c - 1, 'R')

    for r in range(1, target_i + 1):
        U = [dp[c] + grid[r][c] for c in range(m)]

        R = [0] * m
        R[0] = U[0]
        parent_R[r][0] = (r - 1, 0, best_dir[r - 1][0])
        for c in range(1, m):
            from_left = R[c - 1] + grid[r][c]
            if from_left < U[c]:
                R[c] = from_left
                parent_R[r][c] = (r, c - 1, 'R')
            else:
                R[c] = U[c]
                parent_R[r][c] = (r - 1, c, best_dir[r - 1][c])

        L = [0] * m
        L[m - 1] = U[m - 1]
        parent_L[r][m - 1] = (r - 1, m - 1, best_dir[r - 1][m - 1])
        for c in range(m - 2, -1, -1):
            from_right = L[c + 1] + grid[r][c]
            if from_right < U[c]:
                L[c] = from_right
                parent_L[r][c] = (r, c + 1, 'L')
            else:
                L[c] = U[c]
                parent_L[r][c] = (r - 1, c, best_dir[r - 1][c])

        new_dp = [0] * m
        for c in range(m):
            if R[c] <= L[c]:
                new_dp[c] = R[c]
                best_dir[r][c] = 'R'
            else:
                new_dp[c] = L[c]
                best_dir[r][c] = 'L'
        dp = new_dp

    path = []
    curr = (target_i, target_j, best_dir[target_i][target_j])
    while curr is not None:
        r, c, direction = curr
        path.append((r, c))
        curr = parent_R[r][c] if direction == 'R' else parent_L[r][c]
    path.reverse()

    return dp[target_j], path