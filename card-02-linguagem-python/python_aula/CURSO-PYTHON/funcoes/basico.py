# esses valores sao usados quando nao passo o nome ou a idade na chamada
def saudacao(nome='Pessoa', idade=20):
    print(f'Bom dia {nome}!\nVc nem parece ter {idade} anos!')


def soma_e_multi(a, b, x):
    return a + b * x


# essa chamada so roda quando executo o arquivo diretamente
if __name__ == '__main__':
    saudacao('Ana', idade=30)

# def saudacao(nome = 'Pessoa', idade = 20):
#     print('Bom tarde!')
