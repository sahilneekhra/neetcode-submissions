class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def valid_rate(k):
            hours = 0

            for pile in piles:
                hours += (pile + k - 1) // k

                if hours > h:
                    return False

            return True


        left = (sum(piles) + h - 1) // h
        right = max(piles)

        while left <= right:
            mid = left + (right - left) // 2

            if valid_rate(mid):
                right = mid - 1
            else:
                left = mid + 1

        return left
