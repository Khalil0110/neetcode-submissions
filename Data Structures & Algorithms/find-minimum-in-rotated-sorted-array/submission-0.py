class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        k=n
        while k>0 and nums[k-1]<nums[0]:
            k-=1
        print(k)
        if k==n or k==0:
            return nums[0]
        else:
            return nums[k]
        