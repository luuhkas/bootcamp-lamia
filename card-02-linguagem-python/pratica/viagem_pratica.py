# a ideia eh ver se o combustivel que tem no carro da para fazer a viagem
# se nao der, calculo quantos litros faltam e quanto vai precisar gastar


# deixei a classe no modulo veiculo, dentro do pacote viagem
# ai uso o import para trazer ela e fazer as simulacoes aqui
from viagem.veiculo_pratica import Veiculo, VeiculoComReserva
from viagem.resumo_pratica import resumir_viagens


def ler_numero(mensagem, aceitar_zero=False):
    # uso a mesma funcao nas entradas para nao repetir a conversao e os testes
    while True:
        # o input recebe texto, entao converto para numero antes de fazer as contas
        numero = float(input(mensagem))

        # so devolvo o numero quando atende a condicao. senao, peco de novo
        # o zero fica permitido so quando eu passar aceitar_zero como True
        if numero > 0 or (aceitar_zero and numero == 0):
            return numero

        if aceitar_zero:
            print("nao pode ser negativo")
        else:
            print("tem que ser maior que zero")


def main():
    # a lista comeca vazia e recebe os resultados conforme faco as simulacoes
    historico = []
    print("da pra chegar?")

    while True:
        distancia = ler_numero("distancia da viagem em km: ")
        consumo = ler_numero("quantos km o carro faz por litro? ")
        # o tanque pode estar vazio, entao aqui deixo aceitar zero
        # no consumo nao pode, por que vou dividir a distancia por ele
        combustivel = ler_numero("quantos litros tem no tanque? ", True)
        preco = ler_numero("preco do litro (ex: 6.50): ")
        reserva = ler_numero("litros de reserva na chegada (0 para nao usar): ", True)

        # cada simulacao cria um carro com os valores que acabei de informar
        if reserva > 0:
            carro = VeiculoComReserva(consumo, combustivel, reserva)
        else:
            carro = Veiculo(consumo, combustivel)
        resultado = carro.calcular_viagem(distancia, preco)
        # guardo cada simulacao para consultar no final sem refazer as contas
        historico.append(resultado)

        print(f"\ncom esse combustivel da pra andar {resultado['autonomia']:.1f} km")
        if reserva > 0:
            print(f"a conta inclui deixar {reserva:.1f} litros no tanque na chegada")
        # o resultado ja considera a reserva, quando escolho usar ela
        if resultado["litros_faltando"] == 0:
            print("da pra chegar sem abastecer")
        else:
            print(f"precisa abastecer mais {resultado['litros_faltando']:.2f} litros")
            print(f"vai gastar R$ {resultado['custo']:.2f}")

        # nao sei quantas viagens vou testar. continuo ate escolher sair
        resposta = input("\ncalcular outra viagem? (s/n): ")
        if resposta not in ("s", "S"):
            break
        print()

    print("\nhistorico:")
    # o enumerate da o numero da simulacao junto com o resultado guardado
    for i, viagem in enumerate(historico, 1):
        print(f"{i}. viagem de {viagem['distancia']:.1f} km - "
              f"R$ {viagem['custo']:.2f} para abastecer")

    # passo uma lambda para selecionar so as viagens que precisam abastecer
    resumo = resumir_viagens(historico, lambda viagem: viagem['litros_faltando'] > 0)
    print("\nviagens que precisam abastecer:")
    if resumo['mensagens']:
        for mensagem in resumo['mensagens']:
            print(mensagem)
    else:
        print("nenhuma")
    print(f"somando os custos dessas simulacoes: R$ {resumo['total']:.2f}")


# deixo a execucao aqui para comecar so quando rodar esse arquivo diretamente
if __name__ == "__main__":
    main()
