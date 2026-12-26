class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []

        def backtrack(sub,i):
            if i == len(nums):
                res.append(sub.copy())
                return 

            
            sub.append(nums[i])
            backtrack(sub,i+1)


            sub.pop()
            backtrack(sub,i+1)

        backtrack([],0)

        return res
        