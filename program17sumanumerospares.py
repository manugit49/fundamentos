
suma = 0
media = 0
pares = 0
impares = 0
suma_pares = 0
suma_impares = 0
texto = input("Introduce numeros: ")


if (texto.isdigit()):
    longitud = len(texto)
    for i in range(longitud):
        numero = int(texto[i])
        suma += numero
        if (numero % 2 == 0):
            suma_pares += numero
            pares += 1
        else:
            suma_impares += numero
            impares += 1
else:
    while(texto.isalnum):
        print("Debes introducir solo numeros")
        texto = input("Introduce numeros: ")    
media = suma / longitud
print(f"Cantidad de numeros: {longitud}")
print(f"La suma total de los numeros es {suma}")
print(f"La media de los numeros es {media:.2f}")
print(f"La cantidad de numeros pares es {pares}")
print(f"La cantidad de numeros impares es {impares}")
print(f"La suma de numeros pares es {suma_pares}")
print(f"La suma de numeros impares es {suma_impares}")
print("Fin del programa")