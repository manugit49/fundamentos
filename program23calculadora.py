#Programa calculadora
#Pediemos al usuario dos numeros
#Mostraremos un menu con las operaciones disponibles
    #1.- Sumar
    #2.- Restar
    #3.- Multiplicar

#Tendremos funciones/métodos return para cada una de las operaciones
def sumar(numero1, numero2):
    suma = numero1 + numero2
    return suma

def restar(numero1, numero2):
    resta = numero1 - numero2
    return resta

def multiplicar(numero1, numero2):
    multiplicacion = numero1 * numero2
    return multiplicacion

#Petición de dos números al usuario
num1 = int(input("Dame número 1: "))
num2 = int(input("Dame número 2: "))

resultado = sumar(num1, num2)
print(f"El resultado de {num1} + {num2} es {resultado}")
resultado = restar(num1, num2)
print(f"El resultado de {num1} - {num2} es {resultado}")
resultado = multiplicar(num1, num2)
print(f"El resultado de {num1} X {num2} es {resultado}")
print("Fin del programa")


