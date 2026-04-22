# Calculadora de descuentos en supermercado
# ODVA

# variable para solicitar el mondo de compra al usuario
compra = float(input(">.Introduce el total de tu compre en Q: "))

# Coondicional if-elif para validar el total de la compra del usuario
if compra > 500:
    descuento = compra * 0.20
elif compra >= 300:
    descuento = compra * 0.15
elif compra >= 100:
    descuento = compra * 0.10
else:
    descuento = 0

# Variable para almacenar el total de compra menos el descuento
total_pagar = compra - descuento

# Impresion de datos
print("Total antes del descuento: Q",compra)
print("Descuento aplicado Q:",compra)
print("Total a pagar Q:",compra)
