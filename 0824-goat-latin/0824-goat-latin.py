class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        sentence = sentence.split()
        a = 1
        res = []
        for word in sentence:
            if word[0] in ("aeiouAEIOU"):
                new_word = word+"ma"+("a"*a)
                a+=1
                res.append(new_word)

            elif word[0] not in ("aeiou"):
                new_word = word[1:] + word[0] +"ma"+("a"*a)
                a+=1
                res.append(new_word)

        
        return " ".join(res)



        