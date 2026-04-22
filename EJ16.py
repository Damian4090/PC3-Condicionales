# Programa para asignar grupos A o B según nombre y sexo
# ODVA


# Solicitamos los datos al usuario
nombre = input("¿Cómo te llamas? ")
sexo = input("¿Cuál es tu sexo (M o H)? ").upper()

# El grupo A está formado por:
# Mujeres con nombre anterior a la M
# HOMBRES con nombre posterior a la N

if (sexo == "M" and nombre.upper() < "M") or (sexo == "H" and nombre.upper() > "N"):
    grupo = "A"
else:
    grupo = "B"

print(f"Tu grupo es el {grupo}")