# Programa para determinar si un número es par o impar
# ODVA


# Solicitamos un número entero al usuario
numero = int(input("Introduce un número entero: "))

# Evaluamos si el residuo de dividir entre 2 es cero
if numero % 2 == 0:
    print(f"El número {numero} es par.")
else:
    print(f"El número {numero} es impar.")