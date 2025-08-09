print("ingresa tu primer nombre")
nombre = input("> ")
nombre += " "

print("ingresa un numero al azar")
numero = int(input("> "))

texto = nombre * numero

print(f"Tu nombre escrito {numero} veces es: {texto}")