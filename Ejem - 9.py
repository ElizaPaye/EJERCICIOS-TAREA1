# 9.
#Metodos de listas
numeros=[1, 2, 3, 4, 5]
#Adiccionar elementos a una lista
numeros.append(6)
print(numeros)

#Insertar elementos en una posicion determinada de la lista
numeros.insert(0, -1)
print(numeros)

numeros.insert(1, 0)
print(numeros)

#Eliminar elementos de la lista
numeros.remove(0)
print(numeros)  

#Eliminar elementos en su primera aparicion
numeros.remove(1)
print(numeros)  

#verificar si un elemento se encuentra en la lista
print(3 in numeros)

#Tamaño de la lista
print(len(numeros))

#Elimina el contenido de la lista
numeros.clear()
print(numeros)