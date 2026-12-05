# a tupla aceita nomes repetidos, mas nao permite trocar os elementos
nomes = ('Ana', 'Bia', 'Gui', 'Leo', 'Ana')

print('Bia' in nomes)

print(nomes[0])
# nas fatias o inicio entra e o limite final fica de fora
print(nomes[1:3])
print(nomes[1:-1])
print(nomes[2:])
print(nomes[:-2])
print(len(nomes))
print(type(nomes))
print(nomes)
