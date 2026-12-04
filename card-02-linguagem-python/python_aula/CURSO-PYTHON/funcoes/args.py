# o * junta os numeros numa tupla, ai consigo somar sem fixar a quantidade de argumentos
def soma(*nums):
    total = 0
    for n in nums:
        total += n
    return total


# o ** junta os argumentos nomeados num dicionario para consultar nome e nota
def resultado_final(**kwargs):
    status = 'aprovado(a)' if kwargs['nota'] >= 7 else 'reprovado(a)'
    return f'{kwargs["nome"]} foi {status}'
