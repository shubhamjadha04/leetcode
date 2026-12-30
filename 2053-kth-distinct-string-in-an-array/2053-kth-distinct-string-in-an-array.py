class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = {}

        for ch in arr:
            count[ch] = count.get(ch,0)+1

        res = 0
        for ch in count:
            if count[ch] == 1:
                res +=1

            if res == k:
                return ch

        if res < k:
            return ""

        