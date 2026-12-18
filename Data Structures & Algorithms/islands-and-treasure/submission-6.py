class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rn= len(grid)
        cn= len(grid[0])
        q = []
        dc= [[1,0],[-1,0],[0,1],[0,-1]];
        dist=0


        for i in range (0,rn):
            for j in range (0,cn):
                if(grid[i][j]==0):
                    q.append([i,j])
        
        while(len(q)!=0):
            s= len(q)
            print(s)
            dist+=1
            for i in range(0,s):
                tc = q.pop(0)
                r= tc[0]
                c=tc[1]
                for d in  dc:
                    R=r+d[0]
                    C= c+d[1]
                    if R>=0 and R<rn and C>=0 and C<cn and grid[R][C]>dist:
                        grid[R][C]=dist
                        q.append([R,C])
                


        