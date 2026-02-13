array = [29, 10, 14, 37, 13, 5, 42, 18, 7, 33, 21, 1, 50, 9, 26]

print("Array original:")
print(array)

for i in range(len(array)):
    indice_menor = i
    for j in range(i + 1, len(array)):
        if array[indice_menor] > array[j]:
            indice_menor = j
    array[i], array[indice_menor] = array[indice_menor], array[i]

print("\nArray ordenado (ordem crescente):")
print(array)
