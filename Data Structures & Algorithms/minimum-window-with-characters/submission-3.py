class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if len(t) > len(s):
            return ""

        t_count = [0] * 128
        window_count = [0] * 128

        for ch in t:
            t_count[ord(ch)] += 1
        
        required = sum(1 for count in t_count if count > 0)
        formed = 0

        l = 0
        min_len = float('inf')
        final_l = 0

        for r in range(len(s)):

            index = ord(s[r])
            window_count[index] += 1

            if window_count[index] == t_count[index]:
                formed += 1

            while formed == required:

                # Update shortest window
                if r - l + 1 < min_len:
                    min_len = r - l + 1
                    final_l = l

                # Remove left character
                left_index = ord(s[l])
                window_count[left_index] -= 1
            
                if window_count[left_index] < t_count[left_index]:
                    formed -= 1

                l += 1

        if min_len == float('inf'):
            return ""

        return s[final_l:final_l + min_len]
            
            
