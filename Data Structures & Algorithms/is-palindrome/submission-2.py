class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        alpha_numeric_ascii = list(range(ord('A'),ord('Z')+1)) + list(range(ord('a'),ord('z')+1)) + list(range(ord('0'), ord('9')+1))
        while left < right:
            if ord(s[right]) not in alpha_numeric_ascii:
                right -= 1
            elif ord(s[left]) not in alpha_numeric_ascii:
                left+=1
            elif s[left].lower() != s[right].lower():
                return False
            else:
                left+=1
                right-=1
        return True




