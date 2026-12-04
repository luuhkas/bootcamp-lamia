# o range define o inicio, o limite e o passo. o limite final fica de fora
for i in range(10):
    print(i, end=' ')

print('')

for i in range(1, 11):
    print(i, end=' ')

print('')

for i in range(1, 100, 7):
    print(i, end=' ')

print('')

for i in range(20, 0, -3):
    print(i, end=' ')

print('')

nums = [2, 4, 6, 8]

for n in nums:
    print(n, end=' ')

print('')

texto = 'Python é muito massa!'

for letra in texto:
    print(letra, end=' ')

print('')

for n in {1, 2, 3, 4, 4, 4}:
    print(n, end=' ')

print('')

produto = {
    'nome': 'Caneta',
    'preco': 8.80,
    'desconto': 0.5
}

for atrib in produto:
    print(atrib, '==>', produto[atrib], end=' ')

print('')

# com items pego a chave e o valor juntos para mostrar os dados do produto
for atrib, valor in produto.items():
    print(atrib, '=>', valor, end=' ')

print('')

for valor in produto.values():
    print(valor, end=' ')

print('')

for atrib in produto.keys():
    print(atrib, end=' ')

print('')
