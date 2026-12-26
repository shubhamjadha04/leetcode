class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        count= {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        
        res = []
        sub = []

        def backtrack(sub,i):
            if i >= len(digits):
                res.append("".join(sub))
                return 

            
            for ch in count[digits[i]]:
                sub.append(ch)
                backtrack(sub, i+1)
                sub.pop()

            
        backtrack(sub,0)

        return res