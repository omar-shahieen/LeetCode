var dp = map[int]int{}

func solve(n int) int {
    if value, exists := dp[n]; exists {
        return value
    }

    if n < 0 {
        return 0
    }

    if n == 0 {
        return 1
    }

    dp[n] = solve(n-1) + solve(n-2)
    return dp[n]
}

func climbStairs(n int) int {
    return solve(n)
}