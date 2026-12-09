class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        pre_sum = 0
        seen = {0:-1}
        max_len = 0

        for i,num in enumerate(nums):

            if num == 0:
                pre_sum -=1
            
            else:
                pre_sum +=1

            
            if pre_sum in seen:
                length = i - seen[pre_sum]
                max_len = max(max_len, length)

            else:
                seen[pre_sum] = i

        return max_len        