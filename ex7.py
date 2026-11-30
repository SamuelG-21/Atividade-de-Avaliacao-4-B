################################################################
# Descrição: Ler uma matriz A do tipo vetor com 20 elementos
# inteiros e construir uma matriz B de mesma dimensão,
# onde cada elemento de B corresponde ao somatório de 1
# até o valor do elemento correspondente de A.
#
# Parâmetros de entrada: 20 valores inteiros para a matriz A.
#
# Valores de saída: Elementos da matriz B, contendo os
# somatórios correspondentes aos elementos da matriz A.
#
# Autor: Samuel Guimarães
################################################################

matriz_A = []
matriz_B = []

for i in range(20):
    valor = int(input())
    matriz_A.append(valor)

    somatorio = 0
    for j in range(1, valor + 1):
        somatorio += j

    matriz_B.append(somatorio)

for i in range(20):
    print(matriz_B[i])