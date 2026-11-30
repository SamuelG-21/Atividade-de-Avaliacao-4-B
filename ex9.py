################################################################
# Descrição: Ler duas matrizes A e B de uma dimensão,
# contendo 12 elementos cada. A matriz A deve aceitar
# apenas valores divisíveis por 2 ou 3, enquanto a matriz B
# deve aceitar apenas valores que não sejam múltiplos de 5.
# Construir uma matriz C com a junção de A e B.
#
# Parâmetros de entrada: 12 valores para A e 12 valores
# para B, respeitando as condições estabelecidas.
#
# Valores de saída: Elementos da matriz C, contendo
# a junção das matrizes A e B (24 elementos).
#
# Autor: Samuel Guimarães
################################################################


matriz_A = []
matriz_B = []
matriz_C = []

while len(matriz_A) < 12:
    valor = int(input())
    if valor % 2 == 0 or valor % 3 == 0:
        matriz_A.append(valor)

while len(matriz_B) < 12:
    valor = int(input())
    if valor % 5 != 0:
        matriz_B.append(valor)

for elemento in matriz_A:
    matriz_C.append(elemento)

for elemento in matriz_B:
    matriz_C.append(elemento)

for i in range(24):
    print(matriz_C[i])