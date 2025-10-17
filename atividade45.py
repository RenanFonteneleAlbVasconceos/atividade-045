# Controle de Temperatura de Servidores
# Leia 5 temperaturas e mostre a média delas.
# Use um laço para fazer as leituras e cálculos.

lista_temp = []
for n in range(1, 6):
    temp = float(input("Digite aqui a temperatura: "))
    lista_temp.append(temp)
    for c in lista_temp:
        soma = sum(lista_temp)
media = soma / 5
print(f"A média das temperaturas apresentadas é: {media}.")