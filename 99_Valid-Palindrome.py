# Problem: Valid Palindrome II
# Problem Link: https://leetcode.com/problems/valid-palindrome-ii/description/?envType=problem-list-v2&envId=string
# Date: 3rd Dec 2026
# Time taken to solve: 1hr 15mins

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
