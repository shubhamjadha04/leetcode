class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1

        max_water = 0

        while left < right:
            width = right - left
            h = min(height[left], height[right])

            area = width * h

            max_water = max(area,max_water)

            if height[left] > height[right]:
                right-=1

            else:
                left+=1

        return max_water