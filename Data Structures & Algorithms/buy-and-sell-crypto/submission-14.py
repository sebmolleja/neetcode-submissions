class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_sum = 0
        l, r = 0, 0

        while r < len(prices):
            if prices[l] <= prices[r]:
                max_sum = max(max_sum, prices[r] - prices[l])
                r += 1
            else:
                l += 1
                
        
        return max_sum



    """
    [7,1,5,3,6,4]
       l
       r
    """