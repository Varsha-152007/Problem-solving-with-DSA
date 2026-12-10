# Problem: Sum of All Odd Length Subarrays
# Problem Link: https://leetcode.com/problems/sum-of-all-odd-length-subarrays/description/?envType=problem-list-v2&envId=math
# Date: 10th Dec 2026
# Time taken to solve: 35 min

#solution
<
class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        total = 0
        n = len(arr)

        for i in range(n):
            for j in range(i, n):
                if (j - i + 1) % 2 == 1:
                    total += sum(arr[i:j+1])

        return total
      >
