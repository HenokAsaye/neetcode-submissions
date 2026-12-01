class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        window = Counter()
        max_frequency = 0

        max_len = 0

        for right in range(len(s)):
            window[s[right]] +=1
            max_frequency = max(max_frequency,window[s[right]])
            while (right-left+1) - max_frequency >k:
                window[s[left]]-=1
                left +=1
 
            max_len = max(max_len,right-left+1)

        return max_len