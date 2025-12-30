# Script simples que cria uma árvore de Natal, recebe um inteiro que representa a altura

altura = int(input("Insira a altura: "))
espaco = altura - 1
asterisco = 1

for i in range(altura):
    print(" " * espaco + "*" * asterisco)
    espaco = espaco - 1
    asterisco = asterisco + 2

tronco = altura - 1
print(" " * tronco + "*")
print(" " * tronco + "*")
