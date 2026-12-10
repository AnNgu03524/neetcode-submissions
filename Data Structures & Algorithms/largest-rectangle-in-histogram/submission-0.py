class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        A_max = 0
        stack = []
        
        for i, h in enumerate(heights):
            
            left_i = i # left hand side bounding index
            # pop off smaller heights and compute their areas
            while stack and stack[-1][1] > h:
                popped_i, popped_h = stack.pop()
                A = (i - popped_i) * popped_h
                left_i = popped_i
                A_max = A if A>A_max else A_max
            stack.append((left_i, h))

        for i, h in stack:
            A = (len(heights) - i) * h
            A_max = A if A>A_max else A_max

        return A_max