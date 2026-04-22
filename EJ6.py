# Diagnóstico básico de computadora en Soporte Técnico
# ODVA

# Variable para almacenar y soliticar al usuario si la computadora enciende
encendito = input("¿La computradora enciende? (si/no): ")

# Variable para solicitar al usuario si se escucha algun pitido al encender
sonido = input("¿Escuchas algún pitido al encender? (si/no): ")

# Variable para solicitar al usuario si el monitor muestra imagen
imagen = input("¿El monito muestra imagen? (si/no): ")


# Condicional if-elif para validar las respuestas del usuario
if encendito == "no":
    print("Diagnóstico: verificar conexión electrica o fuente de poder.")
# Si enciende
else:
# Evaluamos si hay pitidos
    if sonido == "si":
        print("Diagnóstico: problema de hardware detectado (Memoria RAM, Tarjeta Madre).")
    else:
# Evaluamos si hay imagen
        if imagen == "no":
            print("Diagnóstico: Revisar conexión del monito o tarjeta de video.")
        else:
            print("Diagnóstico: La computadora parece encender correctamente.")