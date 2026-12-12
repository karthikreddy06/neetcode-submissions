class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        X = []
        for c in tokens:
            if c == '+':
                X.append(X.pop() + X.pop())
            elif c == '-':
                a, b = X.pop(), X.pop()
                X.append(b - a)
            elif c == '*':
                X.append(X.pop() * X.pop())
            elif c == '/':
                a, b = X.pop(), X.pop()
                X.append(int(b / a))
            else:
                X.append(int(c))
        return X[0]