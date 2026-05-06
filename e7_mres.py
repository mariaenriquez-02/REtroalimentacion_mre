#Ejercicio siete_MRES
#Escribir una funcion qu muestre una lista de numeros y regrese sus cuadrados

import pyfiglet
titulo = pyfiglet.figlet_format("MARIA")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

def square(sample):
 list = []
 for i in sample:
     list.append(i ** 2)
 return list

print(square([1, 2, 3, 4,5]))
