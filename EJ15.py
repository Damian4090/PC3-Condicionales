# Programa para determinar si un usuario debe tributar
# ODVA

# Solicitamos la edad y los ingresos mensuales
edad = int(input("¿Cuál es tu edad? "))
ingresos = float(input("¿Cuáles son tus ingresos mensuales en Q? "))

# Verificamos si cumple ambas condiciones: mayor de 16 años Y ingresos >= 1000
if edad > 16 and ingresos >= 1000:
    print("Tienes que tributar.")
else:
    print("No tienes que tributar.")
