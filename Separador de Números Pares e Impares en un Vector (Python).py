import random  # Importa el módulo 'random' que permite generar números aleatorios

v = []  # Crea una lista vacía llamada 'v' que almacenará 20 números aleatorios

# Genera 20 números aleatorios entre 1 y 100, y los agrega a la lista 'v'
for i in range(20):
  v.append(random.randint(1, 100))  # 'random.randint(1, 100)' genera un número entero aleatorio entre 1 y 100

# Imprime el vector original con los 20 números generados
print("Vector original \n", v)

vecPar = []   # Lista vacía para guardar los números pares del vector 'v'
vecImpar = [] # Lista vacía para guardar los números impares del vector 'v'

# Recorre los 20 elementos del vector 'v'
for i in range(20):
  if v[i] % 2 == 0:  # Verifica si el número en la posición 'i' es par
    vecPar.append(v[i])  # Si es par, lo agrega a la lista 'vecPar'
  else:
    vecImpar.append(v[i])  # Si es impar, lo agrega a la lista 'vecImpar'

# Imprime los números pares encontrados
print("Vector par\n", vecPar)

# Imprime los números impares encontrados
print("Vector impar\n", vecImpar)
