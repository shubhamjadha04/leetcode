class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        sign = 1

        if x < 0:
            sign = -1
            x = -x

        while x > 0:
            digit = x % 10
            x //= 10

            if res > 214748364:
                return 0

            if res == 214748364:
                if sign == 1 and digit > 7:
                    return 0

                if sign == -1 and digit > 8:
                    return 0

            res = res * 10 + digit

        return res * sign