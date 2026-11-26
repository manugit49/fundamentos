print("********Salario por horas trabajadas*******")
print("Introduzca horas trabajadas")
horas = int(input())
print("Precio por hora")
precio = int(input())
importetotal = 0
horasextra = 0
importeextra = 0
if(horas > 36):
    horasextra = horas - 36
    importeextra = horasextra * 12
importetotal = (36 * precio) + (horasextra * importeextra)
print(importetotal)
print(f"Horas totales trabajadas: {horas}")
print(f"Importe: {importetotal}")
print(f"Horas extra: {horasextra}")
print(f"importe extra: {importeextra}")

