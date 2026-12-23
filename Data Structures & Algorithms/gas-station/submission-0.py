class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        for i in range(n):
            newgas = gas[i:n] + gas[:i] + [gas[i]]
            newcost = cost[i:n] + cost[:i] + [cost[i]]
            currgas = 0
            found = True
            for j in range(n+1):
                currgas += newgas[j]
                if currgas - newcost[j] <0:
                    found = False
                    break
                currgas -= newcost[j]
            if found == True:
                return i
        return -1
            


                