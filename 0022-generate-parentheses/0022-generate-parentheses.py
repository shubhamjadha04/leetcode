class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        bracket= [""] * (n*2)

        def generate(total,i,bracket):
            if i >= len(bracket):
                if total == 0:
                    res.append("".join(bracket))
                    
                
                return 

            if total > n:
                return 

            if total < 0:
                return 

            bracket[i] = "("
            generate(total+1,i+1,bracket)


            bracket[i] = ")"
            generate(total-1,i+1,bracket)

        generate(0,0,bracket)

        return res

        