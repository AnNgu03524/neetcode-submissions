class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # operators follow two prev operands
        # operation order priority reads left to right
        # add to stack left to right, when see an operator, 
        # pop off the 2 numbers 
        # maybe use a switch case for the operators?

        ops = ["+", "-", "*", "/"]
        stack = []

        for token in tokens:
            if token in ops:
                y = stack.pop()
                x = stack.pop()
                stack.append(operate(x, y, token))
            else:
                stack.append(int(token))
        return stack[-1]
            
def operate(x, y, op):
    match op:
        case "+":
            return x + y
        case "-":
            return x - y
        case "*":
            return x * y
        case "/":
            return int(x / y)