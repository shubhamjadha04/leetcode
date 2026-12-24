class Solution:
    def minSubsequence(self, nums: list[int]) -> list[int]:
        nums.sort(reverse=True)

        total = sum(nums)
        curr_sum = 0
        res = []

        for num in nums:
            curr_sum +=num
            res.append(num)

            if curr_sum > total - curr_sum:
                return res

           


        