class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        sub = []

        def backtrack(sub,i):
            if len(sub) ==k:
                res.append(sub.copy())
                return 

            for j in range(i,n+1):
                sub.append(j)
                backtrack(sub,j+1)

                sub.pop()

        backtrack([],1)

        return res

        