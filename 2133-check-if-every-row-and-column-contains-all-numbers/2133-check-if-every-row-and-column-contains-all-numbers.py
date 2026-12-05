class Solution:
    def checkValid(self, matrix: list[list[int]]) -> bool:
        check = []

        for i in range(len(matrix)):
            check.append(i+1)


        for i in range(len(matrix)):
            m = []
            for j in range(len(matrix[i])):
                m.append(matrix[i][j])

            
            for num in check:
                if num not in m:
                    return False
        
        for i in range(len(matrix)):
            m = []
            for j in range(len(matrix[i])):
                m.append(matrix[j][i])

            
            for num in check:
                if num not in m:
                    return False

        
        return True
                    


    
        