class Solution:
    def trap(self, height: List[int]) -> int:
        
        l,r,vol = 0,len(height) - 1,0
        left_max , right_max = height[l], height[r]

        while l < r:
            if left_max < right_max:
                l+=1
                left_max = max(height[l],left_max)
                vol += left_max-height[l]
            else:
                r-=1
                right_max = max(height[r],right_max)
                vol += right_max - height[r]

        return vol