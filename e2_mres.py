#Ejercicio dos MRES
#Escribir en pantalla una cadena y que muestre un saludo
import pyfiglet
titulo = pyfiglet.figlet_format("MARIA")
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

def valor(nombre):
    print("Holaa", nombre,'!')
    return
valor ("Maria")