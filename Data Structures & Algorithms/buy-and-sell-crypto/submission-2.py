class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans=0
        i=0;j=1
        while j<len(prices):
            if prices[j]<=prices[i]:
                i=j
            elif prices[j]>prices[i]:
                ans=max(ans,prices[j]-prices[i])
            j+=1
        return ans        