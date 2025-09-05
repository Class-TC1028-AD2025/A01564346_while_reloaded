# Escribir un programa que pida al usuario que ingrese un número par. El programa debe seguir pidiendo un número hasta que el usuario ingrese un valor que sea par.
es_par = int(input("Ingresa un numero par: "))

while es_par % 2 != 0:
    es_par = int(input("Ingresa un numero par: "))
    if es_par % 2 == 0:
       print ("Es numero par")


 
     