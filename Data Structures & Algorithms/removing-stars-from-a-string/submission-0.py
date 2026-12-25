class Solution:
    def removeStars(self, s: str) -> str:
        stack = [] 
        for char in s:
            if len(stack) == 0:
                stack.append(char)
            elif char != '*':
                stack.append(char)
            elif char == '*' and len(stack) > 0:
                stack.pop()
        return "".join(stack)
        
