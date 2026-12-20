def subset_sum(nums, k):
    n = len(nums)
    if k == 0:
        return True

    if k < 0:
        return False

    dp = [[False] * (k+1) for _ in range(n+1)]

    for i in range(n + 1):
        dp[i][0] = True

    for i in range(1, n + 1):
        num = nums[i - 1]

        for s in range(1, k + 1):
            skip = dp[i-1][s]
            take = dp[i-1][s-num] if s >= num else False

            dp[i][s] = skip or take

    return dp[n][k]
