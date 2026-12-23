class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        leftover = 1
        for i in range(n-1, -1, -1):

            leftover_new = (digits[i] + leftover) // 10
            digits[i] = (digits[i] + leftover) % 10
            leftover = leftover_new

        if leftover:
            digits = [leftover] + digits
        return digits