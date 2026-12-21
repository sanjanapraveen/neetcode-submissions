class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        R= len(heights)
        C=len(heights[0])
        DIR =[[0,1],[0,-1],[1,0],[-1,0]]
        minHeap =[[0,0,0]]
        visited =set()

        while minHeap:
            diff,r,c =heapq.heappop(minHeap)
            if (r,c) in visited:
                continue
            if r==R-1 and c==C-1:
                return diff
            visited.add((r,c))
            
            for dr, dc in DIR:
                newR= r+dr
                newC= c+dc
                if(newR<0 or newR >R-1 or newC<0 or newC>C-1 or (newR, newC)in visited ):
                    continue
                newDiff = max(abs(heights[newR][newC]-heights[r][c]),diff)
                heapq.heappush(minHeap,(newDiff,newR, newC))

        return 0
        