# Problem: Is Subsequence
# Problem Link: https://leetcode.com/problems/is-subsequence/description/?envType=problem-list-v2&envId=string
# Date: 2nd Dec 2026
# Time taken to solve: 35mins

#solution
<
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0

        for j in range(len(t)):
            if i < len(s) and s[i] == t[j]:
                i += 1

        return i == len(s)
      >
#Note: Used two pointers.
