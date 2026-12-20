def can_partition(nums):
    total = sum(nums)

    if total % 2 != 0:
        return False

    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        for s in range(target, num -1, -1):
            dp[s] = dp[s] or dp[s-1]

    return dp[target]