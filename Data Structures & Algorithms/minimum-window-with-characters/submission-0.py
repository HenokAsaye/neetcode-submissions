class Solution:
    def minWindow(self, s: str, t: str) -> str:
        formed = 0
        left = 0
        min_length = float('inf')
        start = 0
        m = len(s)
        t = Counter(t)
        required = len(t)
        window = defaultdict(int)

        for right in range(m):
            window[s[right]] +=1

            if window[s[right]] == t[s[right]]:
                formed +=1

            while formed == required:
                if right - left + 1 < min_length:
                    min_length = right - left + 1
                    start = left

                if t[s[left]] == window[s[left]]:
                    formed -=1
                window[s[left]] -=1
                if not window[s[left]]:
                    del window[s[left]]
                left +=1

        if min_length == float('inf'):
            return ""
        else:
            return s[start:start+min_length]

