class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        indexed_temps = list(enumerate(temperatures))
        stack = []
        output = [0]*len(temperatures)

        for temp in indexed_temps:
            # add it to the top of the stack
            stack.append(temp)
            # compare with previous values and pop off lesser ones
            while len(stack)>=2 and stack[-1][1] > stack[-2][1]:
                lesser_temp = stack.pop(-2)
                output[lesser_temp[0]] = temp[0] - lesser_temp[0]
        # by the end, untouched values are all 0
        return output

