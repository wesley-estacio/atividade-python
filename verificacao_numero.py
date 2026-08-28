numero = int(input("Digite um número: "))
if numero % 2 == 0:
    ver1 = "par"
else: ver1 = "ímpar"

if numero < 0:
    ver2 = "negativo!"
elif numero == 0:
    ver2 = "zero!"
else:
    ver2 = "positivo!"

print("O número digitado é",ver1,"e",ver2)