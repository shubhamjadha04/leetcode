class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        row = 0
        count_one = 0

        for i in range(len(mat)):
            one = mat[i].count(1)

            if one > count_one:
                count_one = one
                row = i

        return [row,count_one]
            


        