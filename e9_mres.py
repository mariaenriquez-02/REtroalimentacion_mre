#Ejercicio nueve MRES
#Una funsion que caulcule el maximo comun divisor

import pyfiglet
titulo = pyfiglet.figlet_format("MARIA")
print(titulo)
from colorama import Fore, init
init()
print(Fore.BLUE + titulo)


def mcd(n, m):
    res = 0
    while(m > 0):
        res = m
        m = n % m
        n = res
    return n
def mcm(n, m):
   if n > m:
       greater = n
   else:
       greater = m
   while (greater % n != 0) or (greater % m != 0):
      greater += 1
   return greater

print(mcd(24,36))
print(mcm(24,36))


