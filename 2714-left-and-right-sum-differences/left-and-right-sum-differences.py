
class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:

        totalsum = sum(nums)
        leftsum = 0
        res = []

        for num in nums:
            rightsum = totalsum - leftsum - num

            res.append(abs(rightsum - leftsum))

            leftsum += num

        return res
