soma = 0

for i in range(5):
    numero = float(input(f"Digite o {i+1}º número: "))

    if i == 0:
        maior = numero
        menor = numero
    else:
        if numero > maior:
            maior = numero

        if numero < menor:
            menor = numero

    soma += numero

media = soma / 5

print("Maior número =", maior)
print("Menor número =", menor)
print("Média =", media)