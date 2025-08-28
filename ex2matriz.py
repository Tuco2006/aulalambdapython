l = int(input('Digite a quantidade de linhas'))
c = int(input('Digite a quantidade de colunas'))

matriz = []
for j in range(l):
    linha = []
    for i in range(c):
        linha.append((i + 1) + j * c)
    matriz.append(linha)

print(matriz)