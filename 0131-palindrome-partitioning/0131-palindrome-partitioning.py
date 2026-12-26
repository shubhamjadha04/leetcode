class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res = []
        
        def backtracking(pel,i):
            if i >= len(s):
                res.append(pel.copy())
                return

            for j in range(i,len(s)):
                sub = s[i:j+1]
                
                if sub == sub[::-1]:
                    pel.append(sub)
                    backtracking(pel,j+1)

                    pel.pop()

        backtracking([],0)
        return res

        