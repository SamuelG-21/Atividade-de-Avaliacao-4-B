################################################################
# Descrição: Ler 15 elementos reais para uma matriz A de
# uma dimensão e construir uma matriz B de mesma dimensão.
# Elementos de índice par devem ser divididos por 2,
# enquanto os demais devem ser multiplicados por 1.5.
#
# Parâmetros de entrada: 15 valores reais para a matriz A.
#
# Valores de saída: Elementos da matriz B após a aplicação
# das operações determinadas pelo enunciado.
#
# Autor: Samuel Guimarães
################################################################

matriz_A = []
matriz_B = []

for i in range(15):
    valor = float(input())
    matriz_A.append(valor)

    if i % 2 == 0:
        matriz_B.append(valor / 2)
    else:
        matriz_B.append(valor * 1.5)

for i in range(15):
    print(f'{matriz_B[i]:.2f}')