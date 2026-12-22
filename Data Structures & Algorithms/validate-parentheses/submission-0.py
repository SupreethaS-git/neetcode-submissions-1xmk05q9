class Solution:
    def isValid(self, s: str) -> bool:
        parMap={')':'(', ']':'[', '}':'{'}
        stack=[]
        for char in s:
            if char in parMap:
                if not stack or parMap[char]!=stack[-1]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(char)
        return not stack