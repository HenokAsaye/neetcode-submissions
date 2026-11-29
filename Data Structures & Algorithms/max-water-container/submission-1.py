class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        i = 0
        j = len(heights)-1
        while i < j:
            current = (j - i) * min(heights[j],heights[i])
            max_area = max(current,max_area)
            if (heights[i] < heights[j]):
                i+=1
            else:
                j-=1
        return max_area