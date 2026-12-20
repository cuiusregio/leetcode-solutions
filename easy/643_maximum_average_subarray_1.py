"""
link : https://leetcode.com/problems/maximum-average-subarray-i/description/
"""


class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum = sum(nums[:k])
        max_sum = window_sum
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]

            max_sum = max(max_sum, window_sum)
        return max_sum / k


example_one = Solution()
print(example_one.findMaxAverage([1, 12, -5, -6, 50, 3], 4))


example_two = Solution()
print(example_two.findMaxAverage([5], 1))
