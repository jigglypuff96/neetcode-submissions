class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i,j = 0, len(heights)-1
        res = 0
        while i < j:
            vol = (j-i)* min(heights[i],heights[j])
            if vol > res:
                res = vol
            if heights[i] < heights[j]:
                i+=1
            elif heights[i] > heights[j]:
                j -= 1
            else:
                i+=1
        return res