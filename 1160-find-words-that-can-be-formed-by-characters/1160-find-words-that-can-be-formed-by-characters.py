
class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        count = {}

        for ch in chars:
            count[ch] = count.get(ch, 0) + 1

        word_sum = 0

        for word in words:
            freq = count.copy()
            valid = True

            for ch in word:
                if ch not in freq or freq[ch] == 0:
                    valid = False
                    break

                freq[ch] -= 1

            if valid:
                word_sum += len(word)

        return word_sum
