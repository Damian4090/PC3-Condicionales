# Programa para division
# ODVA


# Solicitamos los dos números al usuario
numerador = float(input("Introduce el primer número: "))
divisor = float(input("Introduce el segundo número: "))

# Validamos si el divisor es cero
if divisor == 0:
    print("Error: No se puede dividir por cero.")
else:
    resultado = numerador / divisor
    print(f"El resultado de la división es: {resultado}")