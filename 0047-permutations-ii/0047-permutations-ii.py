class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        res = []
        visited = [False] *  len(nums)

        def backtrack(sub,visited):

            if len(sub) == len(nums):
                if sub not in res:
                    res.append(sub.copy())
                return 

            for i in range(len(nums)):
                if visited[i] == False:
                    sub.append(nums[i])
                    visited[i] = True
                    backtrack(sub,visited)

                    sub.pop()
                    visited[i] = False

        backtrack([],visited)
        return res        