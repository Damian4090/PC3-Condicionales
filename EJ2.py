# Evaluación de resultados de una competencia
# ODVA

# Variable para solicitar la posición obtenida por el usuario
posicion = int(input("¿Qué posicion obtuviste en la competencia? "))

# Condicional if-elif para validar la posicion obtenida por el usuario
if posicion == 1:
    print("¡Felicidades, ganaste la medalla de oro!")
elif posicion == 2:
    print("¡Bien hecho! Medalla de plata.")
elif posicion == 3:
    print("¡Buen esfuerzo! Medalla de bronce.")
else:
    print("Gracias por participar")