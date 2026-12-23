class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1,max(piles)
        while l <= r:
            middle = (l+r) // 2 
            sumHours = 0
            for i in piles:
                if (i%middle) == 0:
                    sumHours += i//middle
                else:
                    sumHours += i//middle + 1
            
            
            # print ("after while sumHours = ", sumHours)
            if sumHours > h:
                l = middle + 1
            else:
                r = middle - 1
        return l 
