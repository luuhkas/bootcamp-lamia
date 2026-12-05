b1 = True
b2 = False
b3 = True

# no and todos precisam ser verdadeiros, no or basta um. o not inverte o valor
print(b1 and b2 and b3)
print(b1 or b2 or b3)
print(b1 != b2) # xor ˆ
print(not b1)
print(not b2)

print(b1 and not b2 and b3) 

x = 3
y = 4

print(b1 and not b2 and x < y)
