class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        res =  [0]* len(nums)

        pos = 0
        neg = 1

        for num in nums:
            if num < 0:
                res[neg] = num
                neg+=2

            if num > 0:
                res[pos] = num
                pos+=2

        return res        