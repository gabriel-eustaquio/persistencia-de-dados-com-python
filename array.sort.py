import random

numeros = [random.randint(1, 100) for _ in range(15)]

print("Array original (não ordenado):")
print(numeros)

numeros.sort()
print("\nArray ordenado em ordem crescente:")
print(numeros)

numeros.sort(key=None, reverse=True)
print("\nArray ordenado em ordem decrescente:")
print(numeros)


nome = ["Carlos", "Ana", "Bruno", "Daniela", "Eduardo"]
dataNascimento = ["1990-05-10", "1988-12-22", "2001-01-15", "1995-07-30", "1992-03-18"]
cpf = ["12345678900", "98765432100", "45612378900", "78945612300", "32165498700"]
rg = ["1234567", "7654321", "4567891", "9871234", "3217894"]

print("\nArray de nomes original:")
print(nome)

nome.sort()
print("\nNomes em ordem crescente:")
print(nome)

nome.sort(key=None, reverse=True)
print("\nNomes em ordem decrescente:")
print(nome)

print("\nArray de datas de nascimento original:")
print(dataNascimento)

dataNascimento.sort()
print("\nDatas em ordem crescente:")
print(dataNascimento)

dataNascimento.sort(key=None, reverse=True)
print("\nDatas em ordem decrescente:")
print(dataNascimento)

print("\nArray de CPF original:")
print(cpf)

cpf.sort()
print("\nCPF em ordem crescente:")
print(cpf)

cpf.sort(key=None, reverse=True)
print("\nCPF em ordem decrescente:")
print(cpf)


print("\nArray de RG original:")
print(rg)

rg.sort()
print("\nRG em ordem crescente:")
print(rg)

rg.sort(key=None, reverse=True)
print("\nRG em ordem decrescente:")
print(rg)
