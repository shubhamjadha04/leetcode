class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        visited = [False] * len(nums)


        def backtracking(sub,visited):
            if len(sub) == len(nums):
                res.append(sub.copy())
                return

            
            for i in range(len(nums)):
                if visited[i] == False:
                    sub.append(nums[i])
                    visited[i] = True


                    backtracking(sub,visited)
                    
                    sub.pop()
                    visited[i] = False
                    

        backtracking([],visited)

        return res


            

        