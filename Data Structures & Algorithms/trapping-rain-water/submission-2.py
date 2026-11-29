class Solution:
    def trap(self, heights: List[int]) -> int:
        n = len(heights)
        suffix = [0] * n
        prefix = [0] * n

        prefix [0] = heights[0]
        for i in range(1,n):
            prefix[i] = max(prefix[i-1],heights[i]) 

        suffix[n-1] = heights[n-1]
        for j in range(n-2,-1,-1):
            suffix[j] = max(suffix[j+1],heights[j])

        most_water = 0
        for k in range(len(heights)):
            most_water += min(prefix[k],suffix[k])-heights[k]
        return most_water




        



