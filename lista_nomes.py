nomes = []
total = 0

for i in range(5):
    nomes.append(str(input("Digite um nome: ")))

print("\nOs nome digitados foram:", nomes)

total = len([x for x in nomes if x is not None and x != ""])
print("\nUm total de", total, "nomes foram digitados!")

nomepesquisa = str(input("\nDigite um nome para pesquisa:"))

if nomepesquisa in nomes:
    print("\nO nome digitado (", nomepesquisa, ") foi encontrado na lista!")
else:
    print("\nO nome digitado (", nomepesquisa, ") não foi encontrado na lista!")