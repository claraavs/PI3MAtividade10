total = 0

for i in range(1, 8):
    consumo = float(input(f"Consumo do produto {i} (kg): "))

    total += consumo

    if i == 1:
        maior_consumo = consumo
        produto_maior = i
    else:
        if consumo > maior_consumo:
            maior_consumo = consumo
            produto_maior = i

print("Consumo total =", total, "kg")
print("Produto que mais consome matéria-prima =", produto_maior)