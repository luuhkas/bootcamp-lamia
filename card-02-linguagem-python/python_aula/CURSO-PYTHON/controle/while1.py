total = 0
qtde = 0
nota = 0

while nota != -1:
    nota = float(input('Informe a nota ou -1 para sair: '))
    # o -1 encerra a entrada, mas nao pode entrar na soma nem na quantidade
    if nota != -1:
        qtde += 1
        total += nota

# no final divido o total pela quantidade de notas que entraram
print(f'A média da turma é {total / qtde}')
