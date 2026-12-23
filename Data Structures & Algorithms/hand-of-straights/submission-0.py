class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False

        count = Counter(hand)
        hand.sort()

        for num in hand:
            if count[num] == 0:
                continue

            # 从当前最小还没用掉的 num 开始组一组
            for x in range(num, num + groupSize):
                if count[x] == 0:
                    return False
                count[x] -= 1

        return True
            
        
