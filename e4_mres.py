#Ejercicio cuatro MRES
#Escribir funcion que calcule el total de una factura

import pyfiglet
titulo = pyfiglet.figlet_format("MARIA")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)

def invoice(amount, vat=21):
    return amount + amount+vat/100
print(invoice(1000,10))
print(invoice(1000))