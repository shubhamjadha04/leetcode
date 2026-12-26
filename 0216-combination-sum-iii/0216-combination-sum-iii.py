class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []
        sub = []
        i = 1
        total = 0

        def backtrack(sub,total,i):
            if len(sub) == k:
                if total ==n:
                    res.append(sub.copy())
                return 

            if i > 9:
                return 

            if total > n:
                return 

            sub.append(i)
            backtrack(sub,total+i, i+1)

            sub.pop()
            backtrack(sub,total,i+1)

        backtrack(sub,total,i)

        return res

            

            
        