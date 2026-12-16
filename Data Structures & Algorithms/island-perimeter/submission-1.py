class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        r= len(grid)
        c= len(grid[0])
        visit=set()
        def dfs(i,j):
            if (i <0 or i> r-1 or j<0 or j > c-1 or grid[i][j]==0):
                return 1
            if (i,j) in visit:
                return 0;
            visit.add((i,j)) #mark as visited
            return dfs(i+1,j)+dfs(i-1,j)+dfs(i,j+1)+dfs(i,j-1)
            

        
        for i in range (0,r):
            for j in range(0,c):
                if(grid[i][j]==1):
                    return dfs(i,j)
        return 0
        

