class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        start_set = set(nums)
        longest = 0
        for i in start_set:
            if i-1 not in start_set:
                length = 1
                while i + length in start_set:
                    length+=1
                longest = max(longest,length)
        return longest

            
            
            


        