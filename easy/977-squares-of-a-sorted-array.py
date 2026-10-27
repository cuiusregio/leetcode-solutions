"""
Question link : https://leetcode.com/problems/squares-of-a-sorted-array/description/?envType=problem-list-v2&envId=array

"""


class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        return sorted(num**2 for num in nums)


example_1 = Solution()
print(example_1.sortedSquares([-4, -1, 0, 3, 10]))

example_2 = Solution()
print(example_2.sortedSquares([-7, -3, 2, 3, 11]))
