class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("Inf")] *n
        prices[src] = 0
        for i in range(k + 1): # ！k stops = 最多 k + 1 条边/航班
            temp = prices.copy()
            for fromi,toi, cost in flights:
                if prices[fromi] == float("inf"):
                    continue
                temp[toi] = min(temp[toi],prices[fromi] + cost)
            prices = temp
        if prices[dst] == float("Inf"):
            return -1
        return prices[dst]