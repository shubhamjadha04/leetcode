class Solution:
    def specialArray(self, nums: list[int]) -> int:
        
        
        

        for i in range(len(nums)+1):
            
            l = 0
            for num in nums:
                

                if num >= i:
                    l+=1

            if i == l:
                return i

        
        

        return -1
            


        

        

        