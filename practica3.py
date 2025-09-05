
frase = input("Dame una frase matona: ")
contador_vocales= 0
indice = 0

while indice < len(frase):
    caracter = frase[indice].lower()
    print(caracter)
    if caracter in ["a", "e", "i", "o", "u"]:
        contador_vocales += 1 
    indice += 1

print (f"El numero de vocales es {contador_vocales}")

