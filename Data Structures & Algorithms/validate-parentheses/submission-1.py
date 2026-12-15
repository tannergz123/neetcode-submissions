class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == "(" or c == "[" or c == "{":
                stack.append(c)
            elif c == ")":
                if stack and stack.pop() == "(":
                    continue
                else: return False
            elif c == "}":
                if stack and stack.pop() == "{":
                    continue
                else: return False
            elif c == "]":
                if stack and stack.pop() == "[":
                    continue
                else: return False
        return stack == []

        "([{}])"

        # stack = ([{
