print("Cuantas horas has trabajado hoy?")
horas = int(input("> "))

print("Cuanto ganas por hora en dolares?")
dinero_por_hora = int(input("> "))

ganancia = horas*dinero_por_hora

print("Tu ganancia total de hoy equivalen a " +str(ganancia))

print(f"Teniendo en cuenta tus horas trabajadas: {horas}, y que tu ganancia por hora es: {dinero_por_hora}, tu ganancia total es de: {ganancia}")


print("Eres millonario" if ganancia >= 100 else "trabaja mas duro")