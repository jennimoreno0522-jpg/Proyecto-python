#Jennifer Vanessa Martinez Moreno

# Matriz de sesiones: [ID Cliente, Duracion (segundos), Eventos Clics]
sesiones = [
    [1001, 210, 12],
    [1002, 45,  1 ],
    [1003, 130, 6 ],
    [1004, 200, 9 ],
    [1005, 55,  4 ],
    [1006, 300, 15],
    [1007, 80,  2 ],
]

# Modulo: funcion para clasificar el compromiso de una sesion
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Generacion del informe
print("==============================")
print("  INFORME DE NIVEL DE COMPROMISO")
print("==============================")
print(f"{'ID Cliente':<15} {'Clasificacion'}")
print("-" * 30)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion   = sesion[1]
    clics      = sesion[2]
    nivel      = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<15} {nivel}")

print("==============================")