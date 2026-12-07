# Problem: VMonotonic Array
# Problem Link: https://leetcode.com/problems/monotonic-array/description/?envType=problem-list-v2&envId=array
# Date: 4th Dec 2026
# Time taken to solve: 45mins

#solution
<
class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        inc = True
        dec = True

        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                inc = False

            if nums[i] < nums[i + 1]:
                dec = False

        return inc or dec
        
      >
#Note: Check whether the array is completely increasing or decreasing by comparing adjacent elements.
Is this conversation helpful so far?
