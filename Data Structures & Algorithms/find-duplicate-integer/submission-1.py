class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums_set = set()
        for i in range(len(nums)):
            if nums_set and nums[i] in nums_set:
                return nums[i]
            nums_set.add(nums[i])
        return -1
