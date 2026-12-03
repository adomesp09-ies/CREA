#Lee por teclado números y guárdalo en una lista, el proceso finaliza cuando
#metamos un número negativo. Una vez se ha terminado de rellenar la lista,
#imprímela por pantalla

n=0
lista=[]
while n>=0:
    n=int(input("Introduce un número(número negativo para finalizar): "))
    if n>=0:
        lista.append(n)

print(lista)