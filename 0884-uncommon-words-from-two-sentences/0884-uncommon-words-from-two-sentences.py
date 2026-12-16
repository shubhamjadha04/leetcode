class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        count = {}
        res = []
        s1 = s1.split()
        s2 = s2.split()

        for word in s1:
            count[word] = count.get(word,0)+1

        for word in s2:
            count[word] = count.get(word,0)+1

        for word in count:
            if count[word] == 1:
                res.append(word)

        return res


        

        
        