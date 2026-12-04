from functools import reduce


def resumir_viagens(historico, criterio):
    # recebo a funcao com o criterio para escolher quais viagens entram no resumo
    # o filter faz a selecao e o list junta os resultados para usar depois
    selecionadas = list(filter(criterio, historico))

    # aqui o map pega so o custo de cada viagem selecionada
    custos = list(map(lambda viagem: viagem['custo'], selecionadas))

    # o reduce soma os custos, comecando em zero mesmo se a lista estiver vazia
    total = reduce(lambda acumulado, custo: acumulado + custo, custos, 0)

    # monto as mensagens com compreensao de listas para mostrar no arquivo principal
    mensagens = [
        f"{viagem['distancia']:.1f} km: R$ {viagem['custo']:.2f} para abastecer"
        for viagem in selecionadas
    ]

    return {'mensagens': mensagens, 'total': total}
