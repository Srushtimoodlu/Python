class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:

        def binarySearch(leftBias):
            left = 0
            right = len(nums) - 1
            result = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    result = mid

                    if leftBias:
                        right = mid - 1
                    else:
                        left = mid + 1

                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            return result

        first = binarySearch(True)
        last = binarySearch(False)

        return [first, last]