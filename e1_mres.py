#Ejercicio uno MRES
#Funcion que muestre por pantalla un saludo

import pyfiglet
titulo = pyfiglet.figlet_format("MARIA")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

def saludo():
    print("HOLAAA Amiga :)")
    return
saludo()