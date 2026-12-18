class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        count = {}
        word_sum = 0

        for ch in chars:
            count[ch] = count.get(ch,0)+1

        
        for word in words:
            freq = {}
            s = True
            for ch in word:
                if ch in chars:
                    freq[ch] = freq.get(ch,0)+1

                else:
                    s = False

            
            for ch in freq:
                if freq[ch] > count[ch]:
                    s = False

                    break
                    
            if s:
                word_sum += len(word)

        return word_sum



        