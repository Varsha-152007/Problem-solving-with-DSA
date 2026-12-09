# Problem: Reverse Only Letters
# Problem Link: https://leetcode.com/problems/reverse-only-letters/description/?envType=problem-list-v2&envId=string
# Date: 6th Dec 2026
# Time taken to solve: 45mins

#solution
<
class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPal(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return isPal(left + 1, right) or isPal(left, right - 1)

            left += 1
            right -= 1

        return True
      >
#Note: Used two pointers o compare characters.
