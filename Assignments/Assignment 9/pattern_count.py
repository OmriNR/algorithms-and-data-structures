def pattern_count(str, check):
    if len(check) == 0:
        return 1

    if len(str) == 0:
        return 0

    n = len(str)
    m = len(check)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        dp[i][0] = 1

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if str[i -1] == check[j - 1]:
                dp[i][j] = dp[i-1][j-1] + dp[i-1][j]
            else:
                dp[i][j] = dp[i-1][j]

    return dp[n][m]