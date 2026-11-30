################################################################
# Descrição: Ler uma matriz A de uma dimensão com 10
# elementos numéricos inteiros e identificar a quantidade
# de números ímpares existentes na matriz.
#
# Parâmetros de entrada: 10 valores numéricos inteiros
# para a matriz A.
#
# Valores de saída: Quantidade total de elementos ímpares
# e percentual de elementos ímpares em relação ao total
# de elementos armazenados na matriz.
#
# Autor: Samuel Guimarães
################################################################
impares = []
matriz_A = []
for i in range(10):
    num = int(input(f'Digite o {i+1}° número: '))
    matriz_A.append(num)

for num in matriz_A:
    if num % 2 != 0:
        impares.append(num)

    porcentagem = (len(impares) / len(matriz_A)) * 100

print(f"A porcentagem de números ímpares é: {porcentagem}% ")