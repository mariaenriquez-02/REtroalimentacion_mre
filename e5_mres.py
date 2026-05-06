#Ejercicio cinco MRES
#Escribir funcion que calcule el area de un circulo

import pyfiglet
titulo = pyfiglet.figlet_format("MARIA")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

def circle_area(radius):
    pi = 3.1416
    return pi*radius**2
def cilinder_volumen(radius, high):
    return circle_area(radius)*high
print(cilinder_volumen(3,5))
