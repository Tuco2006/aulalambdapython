lin = 3
col = 4
matriz = []

for j in range(lin):
    linha = []
    for i in range(col):
        linha.append(int(input('Digite um valor')))
    matriz.append(linha)

print(matriz)

qtdedelinhas = len(matriz)
qtdedecolunas = len(matriz[0])
