arquivo = open("texto.txt", "w", encoding="utf-8")

texto = list()

texto.append("Aprender python é legal.\n")
texto.append("Meu curso é o de desenvolvimento fullstack.\n")

arquivo.writelines(texto)

arquivo.close()

print("Arquivo 'texto.txt' criado com sucesso!")
