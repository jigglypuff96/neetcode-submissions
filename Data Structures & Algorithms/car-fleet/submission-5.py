class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = list(zip(position, speed))
        pairs.sort(reverse=True)
        # print (pairs)
        result = 0
        timetaken = -1 
        for pair in pairs:
            # print ("remainder = ", (target - pair[0])% pair[1])
            completeTime = (target - pair[0]) /  pair[1] 
            if completeTime > timetaken:
                timetaken = completeTime
                result += 1
                
        return result
            