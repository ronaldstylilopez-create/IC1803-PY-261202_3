from Laberinto_Noche_en_el_museo import Laberinto, Patrullero, Ladron   # traemos las clases

lab = Laberinto()                                  # laberinto para el nivel del enunciado
lab.cargar_mapa("nivel1.txt")                    # lo cargamos

p = Patrullero([4, 3], ">")                        # el patrullero del nivel: fila 4, columna 3, hacia la derecha
lab.ladrones = [p]                                 # se lo ponemos al laberinto para que hay_ladron_en lo vea
for turno in range(1, 10):                         # simulamos 9 turnos
    destino = p.proximo_movimiento(lab, [1, 1])    # le preguntamos a dónde quiere ir
    p.mover_a(destino)                             # ejecutamos ese movimiento
    print(turno, p.posicion, p.simbolo)