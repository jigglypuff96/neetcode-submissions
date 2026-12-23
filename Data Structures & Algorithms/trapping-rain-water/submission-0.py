class Solution:
    def trap(self, height: List[int]) -> int:
        maxileft = 0
        maxiright = 0
        
        total_len = len(height) 

        prefix = [0]*total_len
        suffix = [0]*total_len

        for i in range(len(height)):
            if maxileft < height[i]:
                prefix[i] = height[i]
                maxileft = prefix[i]
            elif maxileft > height[i]:
                prefix[i] = maxileft
            else:
                prefix[i] = height[i]

            if maxiright < height[total_len - 1 - i]:
                suffix[total_len - 1 - i] = height[total_len - 1 - i]
                maxiright = suffix[total_len - 1 - i]
            elif maxiright > height[total_len - 1 - i]:
                suffix[total_len - 1 - i] = maxiright
            else:
                suffix[total_len - 1 - i] = height[total_len - 1 - i]
        
        res = 0
        for i in range(len(height)):
            res += min(prefix[i], suffix[i]) - height[i]
        return res
        