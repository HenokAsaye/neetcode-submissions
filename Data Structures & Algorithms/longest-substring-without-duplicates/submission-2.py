class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n =  len(s)
        window = set()
        left = 0
        max_len = 0
        for right in range(n):
            while s[right] in window:
                if window:
                    window.remove(s[left])
                left +=1
            window.add(s[right])
            max_len = max(max_len, right-left+1)
        return max_len
            