class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        arr_set = set(arr)

        count = 0

        for num in range(1, max(arr) + k + 1):
            if num not in arr_set:
                count += 1

            if count == k:
                return num