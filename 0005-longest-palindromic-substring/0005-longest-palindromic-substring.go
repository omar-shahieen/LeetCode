
func longestPalindrome(s string) string {
    n := len(s)
    dp := make([][]bool , n )

    for i := range dp {
        dp[i] = make([]bool, n)
        dp[i][i] = true
    }

    start := 0 
    maxLen := 1

    for length := 2 ; length <= n; length++ {

        for i := 0 ; i + length <= n ; i++ {
            j := length + i  - 1

            if s[i] == s[j] {
                if length == 2 {
                    dp[i][j] = true 
                }else {
                    dp[i][j] = dp[i+1][j-1]
                }

            }

            if dp[i][j] && length > maxLen {
                maxLen = length
                start = i
            }
            

        }  
    }
    

    return s[start : start + maxLen]
}
