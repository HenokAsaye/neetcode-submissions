class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        ans = []
        left = 0
        n = len(nums)
        max_val = float('-inf')
        window = []

        for right in range(n):
            if nums[right] > max_val:
                max_val = nums[right]
            window.append(nums[right])

            while len(window) == k:
                ans.append(max_val)
                window.remove(nums[left])
                if window and nums[left] == max_val:
                    max_val = max(window)
                elif not window:
                    max_val = float('-inf')
                left +=1
        return ans