class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = [] 
        operations = ['+', '-', '*', '/']
        for token in tokens:
            if token not in operations:
                stack.append(token)
            elif token in operations:
                num1 = int(stack.pop())
                num2 = int(stack.pop()) 
                if token == '+':
                    add = num1 + num2 
                    stack.append(add)
                elif token == '-':
                    sub = num2 - num1 
                    stack.append(sub)
                elif token == '*':
                    multi = num1 * num2 
                    stack.append(multi)
                elif token == '/':
                    div = int(float(num2/num1))
                    stack.append(div)
        res = stack.pop()
        return int(res)