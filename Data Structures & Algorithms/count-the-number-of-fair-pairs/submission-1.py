# Two ppointers
# Điều kiện:
# + sorted nums
# [-3, 1, 2, 5]
#      L     R
# lower <= 2 < upper
class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        sortedNums = sorted(nums)

        def countPairs(target):
            left = 0
            right = len(nums) - 1
            count = 0

            while left < right:
                total = sortedNums[left] + sortedNums[right]

                if total <= target:
                    count += (right - left)
                    left += 1
                else:
                    right -= 1 

            return count

        return countPairs(upper) - countPairs(lower - 1)
