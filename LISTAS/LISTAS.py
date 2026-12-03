
# Almacena 10 elementos en una lista 
# 1.Imprimirla de las 3 formas
# 2. En horizontal 
# 3.Max, min, long
# 4.Intervalo entre 5:10
# 5.Muestra en orden ascendente y descendente horizontal

num=[ 1,2,3,4,5,6,7,8,9,10]

#De las tres formas (1 y 2):
print(num)

print(num,end="")

print()

for i in num:
    print(i)
print()

#apartado 3

print("El número más grande es: ")
print(max(num))
print()

print("El número más pequeño es: ")
print(min(num))
print()

print("La longitud de la lista es: ")
print(len(num))

#Apartado 4

print()
print("Intervalo entre 5 y 10: ")
for i in range (5,10):
    print(num[i])
print()
print("Como dice la página: ")
print(num[5:10])

#Apartado 5

print()
print("Orden ascendete: ")
print(sorted(num))

print()
print("Orden descendente: ")
print(sorted(num, reverse=True))