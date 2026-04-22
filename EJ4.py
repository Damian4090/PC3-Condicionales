# Sistema de validación de acceso a parque de diversiones
# ODVA

# Variable para solicitar al usuario su estatura
estatura = float(input(">.Introduce tu estatura en metros: "))

# Condicional if-elif para validar la estatura ingresada por el usuario
if estatura >= 1.30:
    print("Puedes subir solo a la montaña rusa")
elif estatura >= 1.20:
    print("Puedes subir con un adulto")
else:
    print("No puedes subir a la montaña rusa")