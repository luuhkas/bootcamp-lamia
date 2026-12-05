a = 3
b = 4.4

print(a + b)

texto = 'Sua idade é...'
idade = 23

# print(texto + str(idade))
print(f'{texto} {idade}')

saudacao = 'bom dia '
print(3 * saudacao)

# PI em maiusculas eh uma convencao, ainda consigo atribuir outro valor
PI = 3.14
PI = 3.1415
# o input vem como texto, entao converto para float antes de calcular a area
raio = float(input('Informe o raio da circ? '))
area = PI * pow(raio, 2)
print(f'A área da circ é {area} m2.')
