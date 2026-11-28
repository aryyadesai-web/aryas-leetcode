
class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        nums.sort()

        largest = nums[-1] * nums[-2]
        smallest = nums[0] * nums[1]

        return largest - smallest
