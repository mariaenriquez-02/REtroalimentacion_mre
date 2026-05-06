#Ejercicio tres MRES
#Escribir una funcion que sea un numero positivo y devulva su factorial+

import pyfiglet
titulo = pyfiglet.figlet_format("MARIA")
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

def factorial(n):
    tmp = 1
    for i in range(n):
        tmp *= i+1
    return tmp
print(factorial(4))
