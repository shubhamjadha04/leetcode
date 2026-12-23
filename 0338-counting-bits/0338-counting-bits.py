class Solution:
    def countBits(self, n: int) -> list[int]:
        res = []

        def binary(n,lst):
            if n ==0 or n==1:
                lst.append(n)
                return lst.count(1)

            digit = n % 2
            lst.append(digit)
            return binary(n//2,lst)

        for i in range(n+1):
            num = binary(i,[])
            res.append(num)

        return res
        