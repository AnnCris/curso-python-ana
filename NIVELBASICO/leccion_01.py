#Tipos de datos Fundamentales en Python
# Enteros
edad = 25
cantidad=-5

# Flotantes
precio=19.99
temperatura=-3.5

# Cadenas de texto
nombre="Juan"
saludo='Hola, ¿cómo estás?'
multi_linea="""Esta es una cadena
de múltiples líneas."""

# Booleanos
es_estudiante=True
tiene_experiencia=False

#NoneType
valor_nulo=None # Representa la ausencia de valor

#operadores aritméticos
suma= 5+3
resta=10-4
multiplicacion=3*4
division=15/3
division_entera=15//4
modulo=15%4
potencia=2**3

#Operadores de comparación
igualdad= (5==5) #True
desigualdad=(5!=3) #True
mayor_que=(10>5) #True
menor_que=(3<8) #True
mayor_igual =(5>=5) #True
menor_igual=(4<=3) #false

#Operadores lógicos
and_logico= True and False #False
or_logico= True or False #True
not_logico= not True #False

#Conversion de tipos
#String a entero
numero = int("123")     # 123

# String a float
decimal = float("3.14") # 3.14

# Número a string
texto = str(42)         # "42"

# Cualquier valor a booleano
bool(1)      # True
bool(0)      # False
bool("")     # False
bool("Hola") # True


#Funnción type() y función input()
# Verificar tipo de dato
type(42)        # <class 'int'>
type("Hola")    # <class 'str'>

# Recibir entrada del usuario
nombre = input("¿Cómo te llamas? ")
edad = int(input("¿Cuántos años tienes? "))


#Ejemplos prácticos

# Ejemplo 1: Calculadora básica
numero1 = 15
numero2 = 4

print(f"Suma: {numero1 + numero2}")
print(f"Resta: {numero1 - numero2}")
print(f"Multiplicación: {numero1 * numero2}")
print(f"División: {numero1 / numero2}")

# Ejemplo 2: Conversión de temperatura
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C son {fahrenheit}°F")

# Ejemplo 3: Operadores lógicos
edad = 20
tiene_licencia = True
puede_conducir = edad >= 18 and tiene_licencia
print(f"¿Puede conducir? {puede_conducir}")


#Ejercicio propuesto
#Ejercicio 1: Crea variables para almacenar tu nombre, edad y ciudad. Imprime un mensaje que diga: "Me llamo [nombre], tengo [edad] años y vivo en [ciudad]"
nombre = "Ana"
edad = 22
ciudad = "El Alto"
print(f"Me llamo {nombre}, tengo {edad} años y vivo en {ciudad}")

#Ejercicio 2: Calcula el área de un rectángulo. Define variables base = 8 y altura = 5, calcula el área e imprímela.
base = 8
altura = 5
area = base * altura
print(f"El área del rectángulo es: {area}")


#Ejercicio 3: Calcula el área de un círculo con radio 7. Usa pi = 3.14159 y la fórmula area = pi * radio ** 2
pi=3.14159
radio = 7
area_circulo = pi * radio ** 2
print(f"El área del círculo es: {area_circulo}")


#Ejercicio 4: Convierte 1500 segundos a minutos y segundos. Por ejemplo: "1500 segundos son 25 minutos y 0 segundos"
segundos=1500
minutos=segundos//60
resto_segundos=segundos%60
print(f"1500 segundos son {minutos} minutos y {resto_segundos} segundos")


#Ejeicio 5: Pide al usuario dos números usando input(), súmalos e imprime el resultado. Importante: Recuerda convertir a int() o float()
num1= int(input("ingrese el primer numero:"))
num2= int(input("ingrese el segundo numero:"))
suma5=num1+num2
print(f"la suma de los dos numeros es:",suma5)



#Ejercicio 6: Crea un programa que determine si un número es par o impar usando el operador módulo %. Usa un número de prueba como numero = 17

numero3=17
if (numero3%2)==0:
    print(f"El numero {numero3} es par")
else:
    print(f"El numero no es par, es impar")



#Ejercicio 7: Calcula el precio final de un producto aplicando un descuento. Define precio_original = 250 y descuento = 15 (en porcentaje), calcula el precio final.
precio_original = 250
descuento = 15
precio_final=precio_original*(descuento/100)
print(f"El prefio final del producto es:", precio_final)


#Ejercicio 8: Intercambia los valores de dos variables sin usar una tercera variable temporal. Inicia con a = 10 y b = 20, al final a debe ser 20 y b debe ser 10.
a = 10
b = 20
a, b = b, a
print(f"a: {a}, b: {b}")


#Ejercicio 9: Calcula el IMC (Índice de Masa Corporal). Define peso = 70 (kg) y altura = 1.75 (metros). Fórmula: IMC = peso / altura²
peso=70
altura=1.75
IMC=peso/altura**2
print(f"El IMC es:", IMC)


#Ejercicio 10: Crea un programa que determine si una persona puede votar. Define edad = 16. Una persona puede votar si tiene 18 años o más. Imprime True o False.
edad_persona=16
edad_votar=18
puede_votar=edad_persona>=edad_votar
print(f"¿Puede votar?, {puede_votar}")