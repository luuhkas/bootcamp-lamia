# print({1, 2, 3})
print(type({1, 2, 3}))

# os valores repetidos ficam so uma vez, por isso o tamanho vai ser tres
conj = {1, 2, 3, 3, 3, 3, 3}
# esse acesso fica comentado por que conjunto nao permite pegar por indice
# print(conj[1])
print(conj)
print(len(conj))