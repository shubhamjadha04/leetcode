class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = {}
        res = []

        for bulb in bulbs:
            if bulb not in count:
                count[bulb] = 1

            elif count[bulb] == 1:
                count[bulb] = 0

            elif count[bulb] == 0:
                count[bulb] = 1

        
        for num in count:
            if count[num] == 1:
                res.append(num)
        res.sort()
        return res
        