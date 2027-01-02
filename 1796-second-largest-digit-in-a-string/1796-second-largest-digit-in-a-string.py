class Solution:
    def secondHighest(self, s: str) -> int:

        high = -1
        second = -1

        for ch in s:
            if ch.isdigit():
                digit = int(ch)

                if digit > high:
                    second = high
                    high = digit

                elif digit < high and digit > second:
                    second = digit

        return second