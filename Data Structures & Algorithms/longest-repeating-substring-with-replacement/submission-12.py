class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        total_counter = {}
        l = 0
        max_len = 0
        max_freq = 0

        for r in range(len(s)):
            total_counter[s[r]] = total_counter.get(s[r], 0) + 1

            max_freq = max(max_freq, total_counter[s[r]])

            while (r - l + 1) - max_freq > k:
                total_counter[s[l]] -= 1
                l += 1

            max_len = max(max_len, r - l + 1)

        return max_len