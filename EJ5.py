# Menú interactivo de selección de bebidas
# ODVA

# Variable para almacenar y solicitar al usuario que elija una opción
opcion = int(input(">.Elige el número de la bebida que deseas: "))

# Condicional if-elif para validar la opción ingresada por el usuario
if opcion == 1:
    print("Has elegido café")
elif opcion == 2:
    print("Has elegido Té")
elif opcion == 3:
    print("Has elegido Chocolate caliente")
else:
    print("Opcion no válida")