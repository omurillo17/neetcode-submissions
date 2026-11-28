class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        pila = []
        for i in tokens:
            if i == "+":
                pila.append(pila.pop() + pila.pop())
            elif i == "*":
                pila.append(pila.pop() * pila.pop())
            elif i == "-":
                b = pila.pop()
                a = pila.pop()
                pila.append(a - b)
            elif i == "/":
                b = pila.pop()
                a = pila. pop()
                pila.append(int(a/b))
            else:
                pila.append(int(i))
        return pila[0]