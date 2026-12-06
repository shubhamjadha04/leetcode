class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        count = 0

        for i in range(len(arr1)):
            max_num = float("inf")
            for j in range(len(arr2)):
                max_num = min(max_num, abs(arr1[i]-arr2[j]))

            if max_num > d:
                count+=1

        

        return count
        