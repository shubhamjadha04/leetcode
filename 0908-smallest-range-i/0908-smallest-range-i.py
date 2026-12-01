class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        if k == 0:
            return max(nums) - min(nums)

        min_num = min(nums) + k
        max_num = max(nums) - k

        return max(0,max_num - min_num)

        
        