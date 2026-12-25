class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:

        candidates.sort()
        res = []
        n = len(candidates)

        def backtrack(sub, index, total):

            if total == target:
                res.append(sub.copy())
                return

            if total > target:
                return

            for i in range(index, n):

                if i > index and candidates[i] == candidates[i-1]:
                    continue

                if total + candidates[i] > target:
                    break

                sub.append(candidates[i])

                backtrack(sub, i+1, total + candidates[i])

                sub.pop()

        backtrack([], 0, 0)

        return res