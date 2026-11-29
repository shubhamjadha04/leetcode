class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        res = []

        for i in range(len(matrix[0])):
            m = []

            for j in range(len(matrix)):
                m.append(matrix[j][i])

            res.append(m)

        return res