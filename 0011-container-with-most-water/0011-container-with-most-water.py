class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        mw = 0

        while left < right:
            wid = right - left
            cw = min(height[left],height[right]) * wid
            mw = max(mw,cw)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return mw