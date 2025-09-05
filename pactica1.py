
#Crear un programa que pida al usuario una contraseña y solo lo deje continuar si ingresa la contraseña correcta.
contraseña_correcta = ("frambuesa")
contraseña_ingresada = ""

contraseña_ingresada= input("Ingrese su contraseña: ")
while contraseña_correcta != contraseña_ingresada:
    print ("Vuelva a intentar")
    contraseña_ingresada =  input("Ingrese contraseña nuevamente")
    if contraseña_ingresada == contraseña_correcta:
        break

print ("Bienvenido")