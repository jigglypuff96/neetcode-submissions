class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # 这题要问清楚面试官，像是【8，7】【4，4】这种其实算是8先到，7后到
        combined = []
        for i in range(len(position)):
            combined.append([position[i], speed[i]])
        combined.sort(reverse=True)
        stack = []
        stack.append(combined[0])
        j = 1
        # print ("combined = ", combined)
        fastest = (target - combined[0][0])/ combined[0][1]
        # print ("fastest original = ",fastest)
        res = 1
        while j < len(position):
            # print ("j = ",j)
            # print ("res =", res)
            if (target - combined[j][0])/ combined[j][1] <= fastest:
                # print ("1. combined[j] = ",combined[j])
                j += 1
            else:
                fastest = (target - combined[j][0])/ combined[j][1]
                # print ("2. combined[j] = ",combined[j])
                res += 1
                j += 1
            
            
        
            
            
        return res