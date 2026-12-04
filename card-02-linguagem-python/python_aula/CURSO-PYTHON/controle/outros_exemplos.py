pessoas = ['Gui', 'Rebeca']
adjs = ['Sapeca', 'Inteligente']

# para cada pessoa, o laco de dentro percorre todos os adjetivos
for p in pessoas:
    for a in adjs:
        print(f'{p} é {a}!')

# pass deixa sem acao. nos exemplos abaixo continue pula a repeticao e break sai do laco
for i in [1, 2, 3]:
    pass

for i in range(1, 11):
    if i % 2 == 1:
        continue
    print(i)

for i in range(1, 11):
    if i == 5:
        break
    print(i)

print('Fim!')
