class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        n = len(heights)
        max_area = 0

        for i in range(n):
            while stack and heights[stack[-1]] > heights[i]:
                popped = stack.pop()

                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i

                current_area = heights[popped] * width
                max_area = max(max_area, current_area)

            stack.append(i)

        while stack:
            popped = stack.pop()

            if stack:
                width = n - stack[-1] - 1
            else:
                width = n

            current_area = heights[popped] * width
            max_area = max(max_area, current_area)

        return max_area


