def bubbleSort(array):
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp


numeros = [64, 34, 25, 12, 22, 11, 90, 88, 76, 45, 3, 27, 59, 100, 1]

print("Array original:")
print(numeros)

bubbleSort(numeros)

print("\nArray ordenado (ordem crescente):")
print(numeros)
