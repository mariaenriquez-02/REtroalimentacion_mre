#Ejercicio ocho MRES
#Muestre una funcion que reciba una lista de numerosimport pyfiglet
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

def statistics(sample):
    stat = {}
    stat['media'] = sum(sample) / len(sample)
    stat['varianza'] = sum(square(sample)) / len(sample) - stat['media'] ** 2
    stat['desviacion tipica'] = stat['varianza'] ** 0.5
    return stat

print(statistics([1, 2, 3, 4, 5]))
