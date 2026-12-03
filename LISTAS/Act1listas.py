#Crea una lista con varios números a tu elección.
# Imprime la suma de únicamente los números pares de la lista

numeros = [3, 72, 41, 9, 16, 50]
sumpar = 0

for n in numeros:
    if n % 2 == 0:
        sumpar = sumpar+n
print("Lista de números:", numeros)
print("La suma de los números pares es:", sumpar)
