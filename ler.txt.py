arquivo = open("loremipsum.txt", "r", encoding="utf-8")

conteudo = arquivo.read()

print("Conteúdo completo do arquivo:\n")
print(conteudo)

arquivo.close()

arquivo = open("loremipsum.txt", "r", encoding="utf-8")


primeira_linha = arquivo.readline()

print("\nPrimeira linha do arquivo:\n")
print(primeira_linha)

arquivo.close()


arquivo = open("loremipsum.txt", "r", encoding="utf-8")

tres_caracteres = arquivo.read(3)

print("\nTrês primeiros caracteres do arquivo:\n")
print(tres_caracteres)

arquivo.close()

print("\nLeitura utilizando WITH:\n")

with open("loremipsum.txt", "r", encoding="utf-8") as arquivo:
    conteudo_with = arquivo.read()
    print(conteudo_with)
