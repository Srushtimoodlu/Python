
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def count(dp):
            ans = 0

            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if dp[i][j] == 1:
                        dp[i][j] = 1 + min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        )

                        ans += dp[i][j] - 1

            return ans

        normal = count([row[:] for row in grid])
        inverse = count([row[:] for row in grid[::-1]])

        return normal + inverse
