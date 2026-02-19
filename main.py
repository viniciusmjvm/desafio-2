# Desafio DIO - Solucionando Algoritmos em Python

def soma(a, b):
    return a + b

def maior_numero(lista):
    return max(lista)

def contador_pares(lista):
    return len([n for n in lista if n % 2 == 0])

if __name__ == "__main__":
    print("Resultado da soma:", soma(5, 3))
    print("Maior número:", maior_numero([10, 5, 30, 2]))
    print("Quantidade de números pares:", contador_pares([1,2,3,4,5,6]))
