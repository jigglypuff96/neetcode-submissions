class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # 牛逼的linkedlist - fast slow pointer
        slow, fast = 0,0
        slow = nums[slow]
        fast = nums[nums[fast]]
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        # 不能停在这里
        #❌ 相遇点只是“在环里某个位置”
        #✅ 重复数是“环的入口”
        # ！！！！！！！！！ 相遇时：起点到入口距离 = 相遇点到入口距离（绕环）
        slow2 = 0
        while slow2 != slow:
            slow = nums[slow]
            slow2 = nums[slow2]
        return slow

