# Problem: Day of the Year
# Problem Link: https://leetcode.com/problems/day-of-the-year/description/?envType=problem-list-v2&envId=string
# Date: 12th Dec 2026
# Time taken to solve: 15 min

#solution
<
class Solution:
    def dayOfYear(self, date: str) -> int:
        from datetime import datetime

        d = datetime.strptime(date, "%Y-%m-%d")
        return d.timetuple().tm_yday
      >
