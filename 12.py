lista3 = [2,4,6,8]

if 2 == 2:
    index = lista3.index(2)
    lista3[index] = 4

else:
    lista3.pop(0)
    lista3.insert(0,1)

print(lista3)