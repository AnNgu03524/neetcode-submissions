class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0 # left
        R = len(heights) - 1 # right
        # initialise
        w, h, AMax = 0, 0, 0
        
        while L <= R:
            w = R - L # width of water
            h = min(heights[L], heights[R]) # height of water
            Acurr = w * h
            if Acurr > AMax:
                AMax = Acurr
            # move the lesser of the two pointers
            elif h == heights[L]:
                L += 1
            elif h == heights[R]:
                R -= 1

        return AMax