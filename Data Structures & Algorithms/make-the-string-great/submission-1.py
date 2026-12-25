class Solution:
    def makeGood(self, s: str) -> str:
        if len(s) == 0:
            return "" 
        
        if len(s) == 1:
            return s 
        
        stack = [] 
        
        for char in s:
            if len(stack) == 0:
                stack.append(char)
            elif len(stack) > 0 and char.islower() and char.upper() == stack[-1]:
                stack.pop()
            elif len(stack) > 0 and char.isupper() and char.lower() == stack[-1]:
                stack.pop()
            else:
                stack.append(char)
        print(stack)
        return "".join(stack)        
