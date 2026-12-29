class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res = []
        horizontal = [0] * n
        lower_di = [0] * (2*n - 1)
        upper_di = [0] * (2*n - 1)
        board = [["."]* n  for _ in range(n)]

        def backtrack(col):
            if col == n:
                res.append(["".join(row) for row in board])
                return 

            for row in range(n):
                if horizontal[row] != 0:
                    continue

                elif upper_di[n-1+col-row] != 0:
                    continue

                elif lower_di[row+col] != 0:
                    continue

                # placed queen
                board[row][col] = "Q"
                horizontal[row]=1
                upper_di[n-1+col-row] = 1
                lower_di[row+col] =1

                backtrack(col+1)

                # backtrack
                board[row][col] = "."
                horizontal[row]=0
                upper_di[n-1+col-row] = 0
                lower_di[row+col] =0

        backtrack(0)

        return res
        