usuario_correto = "admin"

senha_correta = "admin"

numero_de_tent1 = 0
numero_de_tent2 = 0

usuario_tent = str(input("digite usuario"))



while usuario_tent != usuario_correto:
    print("usuario incorreto, tente novamente")
    if numero_de_tent1 == 3:
        break
    usuario_tent = str(input("digite usuario"))
    numero_de_tent1 += 1

else:
    senha_tent = str(input("digite sua senha"))

    while senha_tent != senha_correta:
        print("senha incorreta")
        if numero_de_tent2 == 3:
            break
        senha_tent = str(input("digite sua senha"))
        numero_de_tent2 += 1

    else:
        print(f"bem vindo {usuario_tent}")

