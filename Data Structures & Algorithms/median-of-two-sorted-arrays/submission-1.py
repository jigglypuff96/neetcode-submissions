class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m,n = len(nums1), len(nums2)
        middle = (m + n) //2
        remain = (m+n)%2
        if remain:
            middle += 1
        
        if m < n:
            shorter,longer = nums1, nums2
        else:
            longer,shorter = nums1, nums2
        
        i,j = 0, middle
        while j >= 0 and i <= len(shorter):
            if i < len(shorter):
                shortRight = shorter[i]
            else:
                shortRight = float("inf")
            
            if j < len(longer):
                longRight = longer[j]
            else:
                longRight = float("inf")

            
            if i == 0:
                shortLeft = float("-inf")
            else:
                shortLeft = shorter[i-1]
            if j == 0:
                longLeft = float("-inf")
            else:
                longLeft =  longer[j-1]

            if max(shortLeft, longLeft) <= min(shortRight, longRight):
                break
            else:
                i += 1
                j -= 1
        if remain:
            return max(shortLeft, longLeft)
        else:
            return (max(shortLeft, longLeft) + min(shortRight, longRight))/2   
        

