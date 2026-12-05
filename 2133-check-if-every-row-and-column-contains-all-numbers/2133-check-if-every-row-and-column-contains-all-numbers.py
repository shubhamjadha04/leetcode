class Solution:
    def checkValid(self, matrix: list[list[int]]) -> bool:
        n = len(matrix)
        check = set(range(1,n+1))

        for i in range(n):
            if set(matrix[i]) != check:
                return False

        
        for j in range(n):
            column = set()

            for i in range(n):
                column.add(matrix[i][j])

            if column != check:
                return False

        
        return True

        