# Problem: Number of Lines To Write String
# Problem Link: https://leetcode.com/problems/number-of-lines-to-write-string/description/?envType=problem-list-v2&envId=array
# Date: 30th Nov 2026
# Time taken to solve: 45mins

#solution
<
class Solution:
    def numberOfLines(self, widths: List[int], s: str) -> List[int]:
        lines = 1
        current_width = 0

        for ch in s:
            width = widths[ord(ch) - ord('a')]

            if current_width + width > 100:
                lines += 1
                current_width = width
            else:
                current_width += width

        return [lines, current_width]
      >
