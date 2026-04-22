#  Programa que solicite al usuario su contraseña
# ODVA

# Variables y pedida de datos
contrasenia = "Mianda19"
c = input(">.Ingresa tu contraseña: ")

# Condicional if-elif para verificar si la contraseña es correcta
if c == contrasenia:
    print("Contraseña correcta")
elif c != contrasenia:
    print("Contrasña incorrecta")
else:
    print("Error")