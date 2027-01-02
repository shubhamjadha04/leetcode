class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        sub = []
        self.total = 0
        

        def backtrack(self,sub,idx):
            if idx >= len(nums):
                res = sub.copy()
                sum = 0
                for num in res:
                    sum ^= num

                self.total +=sum
                
                return 

            sub.append(nums[idx])
            backtrack(self,sub,idx+1)


            sub.pop()
            backtrack(self,sub,idx+1)

        backtrack(self,sub,0)

        return self.total

        