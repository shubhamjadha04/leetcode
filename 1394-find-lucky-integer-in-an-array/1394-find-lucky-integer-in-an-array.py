class Solution:
    def findLucky(self, arr: list[int]) -> int:
        count = {}

        for num in arr:
            count[num] = count.get(num,0)+1

    
        max_num = -1
        for num in count:
            if num == count[num]:
                max_num = max(max_num,count[num])

        return max_num
        