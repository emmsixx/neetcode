class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights)-1

        mx = 0

        while l < r:
            hl = heights[l]
            hr = heights[r]
            vol = abs(r-l) * min(hr, hl) 

            if (mx < vol):
                mx = vol

            if hl < hr:
                l += 1
            else:
                r -= 1

        return mx