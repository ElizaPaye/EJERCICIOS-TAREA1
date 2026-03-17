# 6.
#Sentencias

temperatura = int(input("Indica la temperatura: "))
if temperatura > 28:
    print("Esta haciendo calor")
else:
    print("Esta haciendo frio")

if temperatura > 28:
    print("Esta haciendo calor")
elif temperatura > 20:
    print("Es un dia agradable")
elif temperatura > 10:
    print("Hace un poco de frio")
else:
    print("Hace frio, brrr")

print("Proceso concluido")