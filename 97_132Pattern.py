# Problem: 132 Pattern
# Problem Link: https://leetcode.com/problems/132-pattern/description/?envType=problem-list-v2&envId=array
# Date: 1st Dec 2026
# Time taken to solve: 1hr 15mins

#solution
<
class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        stack = []
        second = float('-inf')

        for i in range(len(nums) - 1, -1, -1):
            if nums[i] < second:
                return True

            while stack and nums[i] > stack[-1]:
                second = stack.pop()

            stack.append(nums[i])

        return False
      >
