#Escribir un programa que genere la siguiente secuencia de números: 2, 4, 6, 8, 10... hasta un límite especificado por el usuario.
suma_total = 0
contador = 2

limite_sec = int(input("Ingresa el limite deseado de la secuencia: "))
while contador != limite_sec:
    print (contador)
    contador += 2
