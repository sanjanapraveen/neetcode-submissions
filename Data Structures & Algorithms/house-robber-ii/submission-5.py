class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        

        def findmax(start, end):
            prev2, prev1=0,0
            for n in range (start, end):
                m= max(prev2+nums[n], prev1)
                prev2=prev1
                prev1=m
            return max(prev2,prev1)
        return max(findmax(0,len(nums)-1),findmax(1,len(nums)))
        
        