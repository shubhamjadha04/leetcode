class Solution:
    def countBits(self, n: int) -> list[int]:
        res = []

        def binary(n):
            if n == 0:
                return 0

            return (n % 2) + binary(n // 2)

        for i in range(n + 1):
            res.append(binary(i))

        return res