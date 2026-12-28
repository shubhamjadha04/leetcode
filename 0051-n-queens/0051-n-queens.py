class Solution:
    def isSafe(self,row,col,board):
        durow = row
        ducol = col

        # upper diagonal
        while row >= 0 and col >=0:
            if board[row][col] =="Q":
                return False

            row-=1
            col-=1

        row = durow
        col = ducol

        # same row
        while col >=0:
            if board[row][col] =="Q":
                return False

            col-=1

        row = durow
        col = ducol
        # lower diagonal
        while row < len(board) and col >=0:
            if board[row][col] == "Q":
                return False
            row +=1
            col-=1

        return True

    def solveNQueens(self, n: int) -> list[list[str]]:
        res = []
        board = [["."] *n for _ in range(n)]

        def backtrack(col):
            if col == n:
                res.append(["".join(row) for row in board])
                return 

            for row in range(n):
                if self.isSafe(row,col,board):
                    board[row][col] = "Q"
                    backtrack(col+1)

                    board[row][col] = "."

        backtrack(0)

        return res
        