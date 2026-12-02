
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operations = ["+", "-", "*", "/"]
        stack = []

        for i in range(len(tokens)):
            if tokens[i] not in operations:
                stack.append(int(tokens[i]))
            else:
                first = stack.pop()
                second = stack.pop()

                if tokens[i] == "+":
                    result = second + first

                elif tokens[i] == "-":
                    result = second - first

                elif tokens[i] == "*":
                    result = second * first

                elif tokens[i] == "/":
                    result = int(second / first)

                stack.append(result)

        return stack[-1]
