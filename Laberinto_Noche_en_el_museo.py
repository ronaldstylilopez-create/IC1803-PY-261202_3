class Ladron:
    #E: posicion = [fila,columna]
    #S: n/a
    #R: n/a
    def __init__(self,posicion):
        self.posicion = posicion

    #E: laberinto, posicion_jugador
    #S: n/a
    #R: n/a
    def movimiento(self,laberinto,posicion_jugador):
        pass

class Patrullero(Ladron):
    #E: posicion, direccion("<", ">", "⌃" o "v")
    #S: n/a
    #R: n/a
    def __init__(self, posicion,direccion):
        super().__init__(posicion)
        self.direccion = direccion

    #E: laberinto,poscion_jugador
    #S: actualiza la posicion o su direccion
    #R: n/a
    def movimiento(self,laberinto,poscion_jugador):
        obstaculos = ["#","A","B","C","D","E","F","G","H","I"]
        if self.direccion == "<":
            if laberinto[self.posicion[0]][self.posicion[1]-1] in obstaculos:
                self.direccion = ">"
            else:
                self.posicion[1] -= 1

        elif self.direccion == ">":
            if laberinto[self.posicion[0]][self.posicion[1]+1] in obstaculos:
                self.direccion = "<"
            else:
                self.posicion[1] += 1

        elif self.direccion == "⌃":
            if laberinto[self.posicion[0]-1][self.posicion[1]] in obstaculos:
                self.direccion = "v"
            else:
                self.posicion[0] -= 1

        elif self.direccion == "v":
            if laberinto[self.posicion[0]+1][self.posicion[1]] in obstaculos:
                self.direccion = "⌃"
            else:
                self.posicion[0] += 1

class Vigilante(Ladron):
    #E: posicion
    #S: n/a
    #R: n/a
    def __init__(self, posicion):
        super().__init__(posicion)