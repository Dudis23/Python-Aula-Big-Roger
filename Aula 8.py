# Variáveis
# Definição das primeiras variáveis e contanstes

a = 3
b = 7
c= (a+b)-(b+a)
print(c)
print((a+b)-(b+a))
print((a-b)*(a+c))
print((a-c)*(a+b))
print(a==b or b==c)


# mudança de tipo de uma variável
a = "agora eu entendi tudo"
b = "agora tudo faz sentido"
print(a + b)
print(b)

# definindo uma variável

c = a+b
print(c)

# definição de múltiplas variáveis com valores iguais

x = y = z = 10

print(x)
print(y)
print(z)

# definição de múltiplas variáveis de valores diferentes

x, y, z = 10, 20, 30

print(x)
print(y)
print(z)

# CAPTAÇÃO de input do usuário
nome = str(input("Olá, qual seu nome?"))
print('olá,', nome)

# exemplo 1

valor = str(input("digite um valor"))

if valor>10:
    print("maior")

else:
    print(menor)
