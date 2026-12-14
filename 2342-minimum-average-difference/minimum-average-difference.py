
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        min_diff = float('inf')
        result = 0

        for i in range(n):
            left += nums[i]
            right = total - left

            left_avg = left // (i + 1)

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = right // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                result = i

        return result
