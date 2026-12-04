a = 'valor' # True
a = 0 # False
a = -0.00001 # True
a = '' # False
a = ' ' # True
a = [] # False
a = {} # False

# como fui trocando a, esse teste usa so o ultimo valor. vazio eh avaliado como falso
if a:
    print('Existe!!!')
else:
    print('não existe ou zero ou vazio...')