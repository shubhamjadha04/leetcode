class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        res = set()
        visited = [False] *  len(nums)

        def backtrack(sub,visited):

            if len(sub) == len(nums):
                res.add(tuple(sub))
                
                return 

            for i in range(len(nums)):
                if visited[i] == False:
                    sub.append(nums[i])
                    visited[i] = True
                    backtrack(sub,visited)

                    sub.pop()
                    visited[i] = False

        backtrack([],visited)
        return list(res)        