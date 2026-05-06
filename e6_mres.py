#Ejercicio seis MRES
#Escribir una funcion que muestre los numeros en lista

import pyfiglet
titulo = pyfiglet.figlet_format("MARIA")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

def mean(simple):
    return sum(simple)/len(simple)
print(mean([1,2,3,4,5]))