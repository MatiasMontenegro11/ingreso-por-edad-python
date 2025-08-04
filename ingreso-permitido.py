# Paso 1: Solicitar al usuario que ingrese la edad del cliente
from operator import truediv


edad = int(input("Por favor, ingresa tu edad: "))

# Paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca

permitido = True if edad >= 18 else False # Esto es un ternario, 

# Paso 3: Mostrar al usuario si su cliente puede o no ingrear a la discoteca.

if permitido:
    print("Puedes ingresar a la discoeta")
else:
    print("lo sentidmos mucho, no se puede ingreasr a la discoteca siendo menor de edad")