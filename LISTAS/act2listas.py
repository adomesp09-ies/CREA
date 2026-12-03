#Dada una lista, hacer un programa que indique si está ordenada o no
lista = [5, 6, 8, 10]

ordenada = True
for i in range(len(lista) - 1):
    if lista[i] > lista[i + 1]:
        ordenada = False

print("Lista de números:", lista)
if ordenada:
    print("La lista está ordenada")
else:
    print("La lista no está ordenada")
