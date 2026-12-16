class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if k>len(nums):
            k=k%len(nums)
        print(k)
        print(nums[-k:])
        print(nums[k:])
        print(nums[:-k])
        print(nums[:k])
        nums[:]=nums[-k:]+nums[:-k]

        