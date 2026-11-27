from Laberinto_Noche_en_el_museo import Laberinto, Vigilante   # traemos las clases

lab = Laberinto()
print(lab.cargar_mapa("nivel1.txt"))           # esperado: True

v = Vigilante([1, 1], "O")                     # vigilante en fila 1, columna 1
print(v.posicion_valida([2, 3]))               # esperado: True (método heredado de Ladron)
print(v.posicion_valida("hola"))               # esperado: False
print(v.signo(5), v.signo(-3), v.signo(0))     # esperado: 1 -1 0

# misma fila, camino libre
print(v.ve_al_jugador(lab, [1, 3]))            # esperado: True (la celda (1,2) está libre)
print(v.proximo_movimiento(lab, [1, 3]))       # esperado: [1, 2] (avanza una celda hacia el jugador)

# misma columna, camino libre, en los dos sentidos
w = Vigilante([2, 1], "O")
print(w.proximo_movimiento(lab, [5, 1]))       # esperado: [3, 1] (baja)
x = Vigilante([5, 1], "O")
print(x.proximo_movimiento(lab, [2, 1]))       # esperado: [4, 1] (sube)

# pared en medio
y = Vigilante([1, 3], "O")
print(y.ve_al_jugador(lab, [1, 5]))            # esperado: False (la celda (1,4) es pared)
print(y.proximo_movimiento(lab, [1, 5]))       # esperado: [1, 3] (se queda)

# vitrina cerrada en medio, y luego abierta
z = Vigilante([3, 5], "O")
print(z.ve_al_jugador(lab, [3, 7]))            # esperado: False (la vitrina A en (3,6) tapa la vista)
lab.matriz[3][6] = "."                         # "abrimos" la vitrina a mano
print(z.ve_al_jugador(lab, [3, 7]))            # esperado: True
print(z.proximo_movimiento(lab, [3, 7]))       # esperado: [3, 6]

# casos en que se queda quieto
print(v.proximo_movimiento(lab, [3, 2]))       # esperado: [1, 1] (no están alineados)
print(v.proximo_movimiento(lab, [1, 1]))       # esperado: [1, 1] (misma celda)
print(v.proximo_movimiento(lab, "hola"))       # esperado: [1, 1] (entrada inválida)
print(v.proximo_movimiento("no soy laberinto", [1, 3]))   # esperado: [1, 1] (entrada inválida)