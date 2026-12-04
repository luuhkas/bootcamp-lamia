from functools import reduce

def somar_nota(delta):
    def somar(nota):
        return nota + delta
    # devolvo a funcao ja com o acrescimo escolhido para aplicar em cada nota
    return somar

notas = [6.4, 7.2, 5.4, 8.4]
notas_finais_1 = list(map(somar_nota(1.5), notas)) #precisei colocar list pra poder funcionar no python3
notas_finais_2 = list(map(somar_nota(1.6), notas)) #precisei colocar list pra poder funcionar no python3

print(notas_finais_1)
print(notas_finais_2)

def somar(a, b):
    return a + b

total = reduce(somar, notas, 0)
print(total)

# for i, nota in enumerate(notas):
#     notas[i] = nota + 1.5

# for i in range(len(notas)):
#     notas[i] = notas[i] + 1.5