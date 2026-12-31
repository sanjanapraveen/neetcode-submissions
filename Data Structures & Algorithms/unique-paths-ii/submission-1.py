
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        r = len(obstacleGrid)
        c = len(obstacleGrid[0])

        if obstacleGrid[0][0] == 1 or obstacleGrid[r-1][c-1] == 1:
            return 0

        grid = [[0] * c for _ in range(r)]
        grid[r-1][c-1] = 1

        for i in range(r-1, -1, -1):
            for j in range(c-1, -1, -1):
                if obstacleGrid[i][j] == 1:
                    grid[i][j] = 0
                    continue

                if i == r-1 and j == c-1:
                    continue

                ways = 0
                if i+1 < r:
                    ways += grid[i+1][j]
                if j+1 < c:
                    ways += grid[i][j+1]

                grid[i][j] = ways

        return grid[0][0]
