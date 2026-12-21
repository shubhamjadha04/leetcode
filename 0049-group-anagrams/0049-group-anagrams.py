class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res =[]

        dic = {}

        for word in strs:
            s = "".join(sorted(word))

            if s not in dic:
                dic[s] = [word]

            else:
                dic[s].append(word)

        for word in dic:
            res.append(dic[word])


        return res
        