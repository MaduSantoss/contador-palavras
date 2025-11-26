print("----------------------------------")
print("      Contador de Palavras"        )
print("----------------------------------")

#Pede o input do usuário
texto = input("Digite um texto qualquer: ")

#Transforma o texto em minusculo
texto = texto.lower()

#Remove pontos e virgulas
texto = texto.replace(".", " ")
texto = texto.replace(",", " ")

#Separa o texto em palavras
palavras =texto.split()

#Dicionário para armazenar a contagem de palavras
contador = {}

#Conta as ocorrências de cada palavra
for palavra in palavras:
    if palavra in contador:
        contador[palavra] += 1
    else:
        contador[palavra] = 1

#Exibe o resultado
print("\nContagem de Palavras:")
for palavra, contagem in contador.items():
    print(f"{palavra}: {contagem}")

print("----------------------------------")
print("      Fim do Programa"            )
print("----------------------------------")