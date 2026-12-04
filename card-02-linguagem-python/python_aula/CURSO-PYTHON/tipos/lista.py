nums = [1, 2, 3]
print(type(nums))

# o append coloca no final e o insert abaixo insere na posicao escolhida
nums.append(3)
nums.append(4)
nums.append(500)
print(len(nums))

print(2 in nums)

nums[3] = 100
nums.insert(0, -200)

# o indice comeca em zero. com -1 pego o ultimo e com -2 o penultimo
print(nums[6])
print(nums[-1])
print(nums[-2])
print(nums)
