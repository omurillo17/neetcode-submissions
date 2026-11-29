class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        r = [0] * len(temperatures)
        pila = []
        
        for i, tmp in enumerate(temperatures):
            while pila and tmp > temperatures[pila[-1]]:
                anterior =  pila.pop()
                r[anterior] = i - anterior
            
            pila.append(i)
        return r