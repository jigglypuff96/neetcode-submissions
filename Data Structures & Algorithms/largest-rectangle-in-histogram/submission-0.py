class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        num = len(heights)
        rightMinStack = []
        rightMinRecord = [i for i in range(num)]

        leftMinStack = []
        leftMinRecord = [i for i in range(num)]

        for i in range(num):
            while i < num and rightMinStack and heights[rightMinStack[-1]]>heights[i]:
                rightMinRecord[rightMinStack[-1]] = i
                rightMinStack.pop()
            rightMinStack.append(i)
        while rightMinStack:
            rightMinRecord[rightMinStack[-1]] = num
            rightMinStack.pop()

        for j in range(num-1,-1,-1):
            while j > -1 and leftMinStack and heights[leftMinStack[-1]]>heights[j]:
                leftMinRecord[leftMinStack[-1]] = j
                leftMinStack.pop()
            leftMinStack.append(j)

        while leftMinStack:
            leftMinRecord[leftMinStack[-1]] = -1
            leftMinStack.pop()

        maxi = 0
        for k in range(num):
            maxi = max(maxi, heights[k]* (rightMinRecord[k] - leftMinRecord[k] - 1))
        return maxi



        

            