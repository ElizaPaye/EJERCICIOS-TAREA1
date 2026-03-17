# 12.

#Diccionarios -> almacenan datos en pares clave-valor
mi_diccionario={'nombre':'Elizabeth Paye', 'edad':22, 'ciudad':'La Paz'}
print(mi_diccionario)

#Acceder a un valor
print(mi_diccionario['nombre'])
print(mi_diccionario['ciudad'])

#Agregar elementos
mi_diccionario['profesion']='Ingeniera'
print(mi_diccionario)   

#Eliminar un elemento
del mi_diccionario['ciudad']
print(mi_diccionario)

#Obtener claves de diccionario  
print(mi_diccionario.keys())

#Obtener valores de diccionario
print(mi_diccionario.values())

#Verificar si una clave existe en el diccionario
if 'ciudad' in mi_diccionario:
    print("clave encontrada")

#Recorrido de un diccionario
for clave, valor in mi_diccionario.items():
    print("[Clave: ]", clave, "[Valor: ]", valor)
