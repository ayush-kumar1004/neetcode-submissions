class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sum = nums[0]
        max_sum = nums[0]
        for i in range(1,len(nums)):
            if sum < 0:
                sum = 0
            sum += nums[i]

            max_sum = max(max_sum,sum)
        return max_sum

        