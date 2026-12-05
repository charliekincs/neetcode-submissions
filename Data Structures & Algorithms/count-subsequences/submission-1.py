class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n, m = len(s), len(t)

        dp = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(i, n):
                if i == 0:
                    dp[i][j] = dp[i][j - 1] if t[i] != s[j] else 1 + dp[i][j - 1]
                else:
                    dp[i][j] = dp[i - 1][j - 1] + dp[i][j - 1] if t[i] == s[j] else dp[i][j - 1]
            print(dp[i])
        return dp[-1][-1]
