class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        simbolos = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: int(a / b)
        }
        pila = []

        for i in tokens:
            if i in simbolos:
                b = pila.pop()
                a = pila.pop()
                pila.append(simbolos[i](a, b))
            else:
                pila.append(int(i))

        return pila[0]