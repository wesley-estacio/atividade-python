nome = str(input("Digite o nome do aluno: "))
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = float(nota1 + nota2 + nota3) / 3

if media >= 7:
    resultado = "Aprovado!"
elif media >= 5:
    resultado = "Em recuperação!"
else:
    resultado = "Reprovado!"

print("O aluno", nome, "obteve a média", f"{media:.2f}", "e foi", resultado)