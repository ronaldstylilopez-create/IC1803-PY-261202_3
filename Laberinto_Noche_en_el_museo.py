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
        super().__init__(self, posicion)
        self.direccion = direccion