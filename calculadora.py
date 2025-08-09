print("ingresa dos numeros")
num1 = float(input("Numero 1: "))
num2 = float(input("Numero 2: "))

suma = num1 + num2

resta = num1 - num2

multiplicacion = num1 * num2

if num2 != 0:
    division = num1 / num2
else:
    division = "está indefinido";
    
potencia = num1 ** num2

if num2 != 0:
    modulo = num1 % num2
else:
    modulo = "está indefinido"

print(f"""
      suma: {suma}
      resta: {resta}
      multiplicación: {multiplicacion}
      division: {division}
      potencia: {potencia}
      modulo = {modulo}
      
      """)