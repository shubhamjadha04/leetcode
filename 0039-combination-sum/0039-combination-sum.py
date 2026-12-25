class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        total = 0
        i = 0
        sub = []
        res = []

        def make_sub(sub, i, total):
            if i >= len(candidates):
                if total == target:
                    res.append(sub.copy())

                return

            if total > target:
                return 

            sub.append(candidates[i])
            make_sub(sub,i,total + candidates[i])


            sub.pop()
            make_sub(sub,i+1, total)

        make_sub(sub,i,total)

        return res
        