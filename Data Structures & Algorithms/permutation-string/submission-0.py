class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m =len(s2)
        if n > m:
            return False
        left = 0
        s1 = Counter(s1)
        window = defaultdict(int)
        for right in range(m):
            window[s2[right]] += 1
            while right-left+1 == n:
                print(window,"window")
                if window == s1:
                    
                    return True
                window[s2[left]] -=1
                if not window[s2[left]]:
                    del window[s2[left]]
                left +=1
        return False
        