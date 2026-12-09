# Problem: Rotate String
# Problem Link: https://leetcode.com/problems/rotate-string/description/?envType=problem-list-v2&envId=string
# Date: 5th Dec 2026
# Time taken to solve: 2mins

#solution
<
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        return len(s) == len(goal) and goal in (s + s)
      >
  
#Note: A string is a rotation of another string if it appears in the concatenation of that string with itself, provided both lengths are equal.
