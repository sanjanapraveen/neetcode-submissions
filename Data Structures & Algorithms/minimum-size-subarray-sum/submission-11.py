class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        l=0
        r=0
        sums=0
        res=float("inf")
    
        
        while(r< len(nums)):
            print(res)
            sums+=nums[r]
            if sums >=target:
                while(l <=r and sums>=target):
                    res= min(res, r-l+1)
                    sums-=nums[l]
                    l+=1
                    
            r+=1


        return 0 if res==float("inf") else res

        