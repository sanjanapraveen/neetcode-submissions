class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l=1
        r= max(piles)
        res= r
        timeTaken=0
        for b in piles:
            timeTaken+=math.ceil(b//r)
        if timeTaken >h:
            return False

        def canFinish(mid):
            timeTaken = 0
            for b in piles:
                timeTaken+= math.ceil(b/mid)
            if timeTaken <= h:
                return True
            return False

        while(l<=r):
            mid=(l+r)//2
            if canFinish(mid):
                res= min(res,mid)
                r=mid-1
            else:
                l=mid+1
        return res
        