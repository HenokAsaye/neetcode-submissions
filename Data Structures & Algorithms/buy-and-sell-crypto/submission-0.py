class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n =  len(prices)
        left = 0
        result = 0

        for right in range(n):
            while prices[right] < prices[left]:
                left +=1
            
            result = max(result,prices[right]-prices[left])
            print(result)
        return result

        
            

        