class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:

        nums.sort()
        res = []
        visited = [False] * len(nums)

        def backtrack(sub):

            if len(sub) == len(nums):
                res.append(sub.copy())
                return

            for i in range(len(nums)):

                if visited[i]:
                    continue

                if i > 0 and nums[i] == nums[i-1] and not visited[i-1]:
                    continue

                sub.append(nums[i])
                visited[i] = True

                backtrack(sub)

                sub.pop()
                visited[i] = False

        backtrack([])
        return res