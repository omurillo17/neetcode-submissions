class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        carros = []
        pila = []

        for i in range(len(position)):
            carros.append([position[i], speed[i]])
        
        carros.sort(reverse=True)

        for carro in carros:
            pos = carro[0]
            vel = carro[1]

            tiempo = (target - pos) / vel

            if len(pila) == 0 or tiempo > pila[-1]:
                pila.append(tiempo)
            
        return len(pila)