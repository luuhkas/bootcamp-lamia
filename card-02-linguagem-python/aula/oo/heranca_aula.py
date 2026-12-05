class Carro:
    def __init__(self):
        self._velocidade = 0

    @property
    def velocidade(self):
        return self.__velocidade

    def acelerar(self):
        self._velocidade += 5
        return self._velocidade

    def frear(self):
        self._velocidade -= 5
        return self._velocidade

class Uno(Carro):
    pass

# a ferrari herda de carro e muda o acelerar usando duas chamadas ao metodo da classe pai
class Ferrari(Carro):
    def acelerar(self):
            super().acelerar()
            return super().acelerar()   

 
c1 = Ferrari()
print(c1.acelerar())
print(c1.acelerar())
print(c1.acelerar())
print(c1.frear())
print(c1.frear())
print(c1.frear())