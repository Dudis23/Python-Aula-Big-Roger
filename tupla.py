numeros = (10,20,30,40,50,60,70,80,90,100)

if 100 in numeros:
    print("100% encontrado!!!")
else:
    print("número não encontrado ;-;")




nome = ("ana","maria","julia")

if "ana" in nome:
    print ("Ana está presente")
else:
    print ("Ana não foi encontrada")

valores = (20,30,40,50,60)

if 20 > 10:
    print ("maior que 10")

else:
    print ("menor que 10")

#segunda atividade

lista1 = [1,2,3,4,5,6,7,8,9,10]

if 3 in lista1:
    index = lista1.index(3)
    lista1[index] = 33

else:
    lista1.append(3)

print (lista1)

lista2 = ["banana","maça","abacaxi"]

if "uva" in lista2:
    index = lista2.index("uva")
    lista2[index] = 33

else:
    lista2.append("uva")


print(lista2)

lista3 = [2,3,6,8]

if lista3[0] % 3:
    index = lista3.index(lista3[0])
    lista3[index] = lista3[0]*2

else:
    lista3.pop(0)
    lista3.insert(0,lista3[0]/2)

print(lista3)

#terceira atividade

dados2 = {"nome": "Enzo", "idade":  15}

if "idade" > 18:
    set("minoridade")

