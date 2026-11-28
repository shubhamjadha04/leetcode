class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        res = []
        for i in range(len(image)):
            m = []
            for j in range(len(image[i])-1,-1,-1):
                m.append(image[i][j])
            res.append(m)

        for i in range(len(res)):
            for j in range(len(res[i])):
                if res[i][j] == 0:
                    res[i][j] = 1
                elif res[i][j] == 1:
                    res[i][j] = 0
        return res
        