class Solution:
    def reverseWords(self, s: str) -> str:
        arr= s.split()
        res = []

        for word in arr:
            res.append(word[::-1])


        return " ".join(res)

        