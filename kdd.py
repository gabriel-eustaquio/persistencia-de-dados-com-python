import time

def bubble_sort(array):
    arr = array.copy()
    for i in range(len(arr)):
        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def selection_sort(array):
    arr = array.copy()
    for i in range(len(arr)):
        indice_menor = i
        for j in range(i + 1, len(arr)):
            if arr[indice_menor] > arr[j]:
                indice_menor = j
        arr[i], arr[indice_menor] = arr[indice_menor], arr[i]
    return arr


def python_sort(array):
    arr = array.copy()
    arr.sort()
    return arr


palavras = list()

with open("loremipsum.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        linha = linha.strip().lower()
        palavras_linha = linha.split()
        palavras.extend(palavras_linha)

print(f"\nQuantidade total de palavras: {len(palavras)}")


inicio = time.time()
resultado_bubble = bubble_sort(palavras)
fim = time.time()
tempo_bubble = fim - inicio

print("\nResultado Bubble Sort:")
print(resultado_bubble[:20])  
print(f"Tempo Bubble Sort: {tempo_bubble:.6f} segundos")

inicio = time.time()
resultado_selection = selection_sort(palavras)
fim = time.time()
tempo_selection = fim - inicio

print("\nResultado Selection Sort:")
print(resultado_selection[:20])
print(f"Tempo Selection Sort: {tempo_selection:.6f} segundos")

inicio = time.time()
resultado_python = python_sort(palavras)
fim = time.time()
tempo_python = fim - inicio

print("\nResultado Sort Nativo do Python:")
print(resultado_python[:20])
print(f"Tempo Sort Nativo: {tempo_python:.6f} segundos")


with open("palavras_ordenadas.txt", "w", encoding="utf-8") as arquivo_saida:
    for palavra in resultado_python:
        arquivo_saida.write(palavra + "\n")

print("\nArquivo 'palavras_ordenadas.txt' criado com sucesso!")
