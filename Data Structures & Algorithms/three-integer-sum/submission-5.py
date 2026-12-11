class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res =[]
        nums.sort()
        [-4,-1,-1,0,1,2]

        for  i in range (0,len(nums)):
            l=i+1
            r=len(nums)-1
            if (i>0 and nums[i-1]==nums[i]):
                continue
            while(l<r):
                if(nums[i]+nums[l]+nums[r]==0):
                    res.append([nums[i],nums[l],nums[r]])
                    l=l+1
                    r=r-1
                    print("hreere", l)
                    while(l<r and nums[l]==nums[l-1]):
                        l=l+1
                    while(l<r and nums[r]==nums[r+1]):
                        r=r-1
                elif (nums[i]+nums[l]+nums[r]>0):
                    r=r-1
                else:
                    l=l+1
        return res;

        