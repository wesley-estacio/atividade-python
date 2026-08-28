operacao = int(input("Qual operação deseja realizar? \n"
                     "1 - Soma\n"
                     "2 - Subtração\n"
                     "3 - Multiplicação\n"
                     "4 - Divisão\n"))

if operacao not in (1, 2, 3, 4):
    print("A opção digitada (",operacao,") não é válida!")
else:
    num1 = int(input("Digite o primeiro número:\n"))
    num2 = int(input("Digite o segundo número:\n"))
    if operacao == 1:
        tipo = "soma"
        resultado = num1 + num2

    elif operacao == 2:
        tipo = "subtração"
        resultado = num1 - num2

    elif operacao == 3:
        tipo = "multiplicação"
        resultado = num1 * num2
    elif operacao == 4 and num2 > 0:
        tipo = "divisão"
        resultado = num1 / num2
    else:
        print("Os valores digitados não são válidos!")
        resultado = None

    if resultado is not None:
        print("O valor da ", tipo, " entre ", num1, " e ", num2, " é: ", resultado)