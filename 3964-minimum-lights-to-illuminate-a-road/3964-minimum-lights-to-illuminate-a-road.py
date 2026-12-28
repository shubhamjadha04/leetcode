class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):

            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Use prefix sum to identify already illuminated positions
        active = 0
        visible = [False] * n

        for i in range(n):
            active += diff[i]
            visible[i] = active > 0

        # Step 3: Greedily place additional bulbs
        i = 0
        res = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                # Place bulb as far right as possible while covering i
                pos = min(i + 1, n - 1)

                # This bulb illuminates up to pos + 1
                right = min(n - 1, pos + 1)

                res += 1

                # Skip all positions covered by this bulb
                i = right + 1

        return res