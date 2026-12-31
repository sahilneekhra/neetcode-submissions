class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        l = 0
        r = len(nums) - 1
        c_min = nums[0]
        while l <= r:
            mid = (l + r)//2
            if nums[mid] < c_min:
                r = mid - 1
                c_min = nums[mid]
            else:
                l = mid + 1
        return c_min
            
