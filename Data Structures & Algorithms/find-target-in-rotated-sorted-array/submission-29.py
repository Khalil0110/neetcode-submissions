class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n=len(nums)
        k=n
        while nums[k-1]<=nums[0] and k > 0:
            k-=1
        print(k)
        if k<0 or k == n-1 or k==n:
            if target in nums:
                return nums.index(target)
            else:
                return -1
        elif target>nums[0]:
            print("1st case")
            if target in nums[:k]:
                return nums[:k].index(target)
            else:
                return -1
        else:
            print("2nd case")
            if target in nums[k:]:
                return nums[k:].index(target)+k
            else:
                return -1        