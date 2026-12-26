class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        l = len(nums)
        prf_sum = [1] * l
        suf_sum = [1] * l

        for i in range(1,l):
            prf_sum[i] = nums[i-1]*prf_sum[i-1]
        for j in range(l-2,-1,-1):
            suf_sum[j] = nums[j+1]*suf_sum[j+1]
        result = []
        # print(prf_sum)
        # print(suf_sum)
        for j in range(len(nums)):
            result.append(prf_sum[j]*suf_sum[j])
        return result



            
            