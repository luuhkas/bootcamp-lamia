class Veiculo:
    def __init__(self, consumo, combustivel):
        # esses valores ficam no proprio objeto para usar nos calculos da viagem
        self.consumo = consumo
        self.combustivel = combustivel

    def autonomia(self):
        # aqui pego quantos km o carro faz com os litros que tem agora
        return self.consumo * self.combustivel

    def litros_necessarios(self, distancia):
        # divido os km pelos km por litro para saber quantos litros o trajeto pede
        return distancia / self.consumo

    def calcular_viagem(self, distancia, preco):
        # depois tiro o que ja tem no tanque para saber quanto falta abastecer
        litros_necessarios = self.litros_necessarios(distancia)
        falta = litros_necessarios - self.combustivel

        # se ja tem combustivel suficiente, deixo o que falta em zero
        if falta < 0:
            falta = 0

        # retorno os dados num dicionario para acessar cada resultado pelo nome
        # a apresentacao fica no arquivo principal e aqui ficam as contas
        return {
            "distancia": distancia,
            "autonomia": self.autonomia(),
            "litros_faltando": falta,
            "custo": falta * preco,
        }


class VeiculoComReserva(Veiculo):
    def __init__(self, consumo, combustivel, reserva):
        # aproveito a inicializacao do veiculo e acrescento a reserva
        super().__init__(consumo, combustivel)
        self.__reserva = 0
        self.reserva = reserva

    @property
    def reserva(self):
        return self.__reserva

    @reserva.setter
    def reserva(self, valor):
        # a reserva eh o que quero deixar no tanque na chegada, nao pode ser negativa
        if valor >= 0:
            self.__reserva = valor

    def litros_necessarios(self, distancia):
        # uso a conta da classe pai e somo os litros que quero manter de reserva
        return super().litros_necessarios(distancia) + self.reserva
