#1

print("WHILE")

e = 1

while e < 6:
    print(e)
    e += 1


#2

print("BREAK")

i = 1

while i < 6:
    print(i)
    if i == 3:
        break
    i += 1


#3

print("CONTINUE")

f = 0

while f < 6:
    f += 1

    if f == 3:

        continue
    print(f)

#4

print("ELSE")

r = 1

while r < 6:
    print(r)
    r += 1
else:
    print('r não é mais menor que 6')




