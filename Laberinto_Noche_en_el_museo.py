import random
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
        #debo incluir la S como obstaculo?
        obstaculos = ["#","A","B","C","D","E","F","G","H","I",">", "<", "^", "v","O","X"]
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

    #E: posicion, posicion_jugador
    #S: actualiza los movimientos de los objetoos Vigilante
    #R: n/a
    def movimiento(self,laberinto,posicion_jugador):
        #si hay otro ladron en medio debo contarlo como obstaculo?
        obstaculos = ["#","A","B","C","D","E","F","G","H","I"]
        if self.posicion[0] == posicion_jugador[0]:
            no_hay_obstaculos = True
            if posicion_jugador[1] > self.posicion[1]:
                for col in range(self.posicion[1] + 1, posicion_jugador[1]):
                    if laberinto[self.posicion[0]][col] in obstaculos:
                        no_hay_obstaculos = False
                if no_hay_obstaculos:
                    self.posicion[1] += 1
            else:
                for col in range(self.posicion[1]-1, posicion_jugador[1], -1):
                    if laberinto[self.posicion[0]][col] in obstaculos:
                        no_hay_obstaculos = False
                if no_hay_obstaculos:
                    self.posicion[1] -= 1

        elif self.posicion[1] == posicion_jugador[1]:
            no_hay_obstaculos = True
            if posicion_jugador[0] > self.posicion[0]:
                for fil in range(self.posicion[0]+1, posicion_jugador[0]):
                    if laberinto[fil][self.posicion[1]] in obstaculos:
                        no_hay_obstaculos = False
                if no_hay_obstaculos:
                    self.posicion[0] += 1
            else:
                for fil in range(self.posicion[0]-1, posicion_jugador[0],-1):
                    if laberinto[fil][self.posicion[1]] in obstaculos:
                        no_hay_obstaculos = False
                if no_hay_obstaculos:
                    self.posicion[0] -= 1

class Errante(Ladron):
    #E: posicion
    #S: n/a
    #R: n/a
    def __init__(self, posicion):
        super().__init__(posicion)

    #E: laberinto, posicion_jugador
    #S: actualiza los movimeintos del objeto Errante
    #R: n/a
    def movimiento(self, laberinto, posicion_jugador):
        obstaculos = ["#","A","B","C","D","E","F","G","H","I",">", "<", "^", "v","O","X"]
        posible_movimiento = [[self.posicion[0]-1,self.posicion[1]],[self.posicion[0]+1,self.posicion[1]],[self.posicion[0],self.posicion[1]-1],[self.posicion[0],self.posicion[1]+1]]
        movimientos_libres = []
        for i in posible_movimiento:
            if laberinto[i[0]][i[1]] not in obstaculos and i != posicion_jugador:
                movimientos_libres += [i]
        self.posicion = random.choice(movimientos_libres)

class Laberinto():
    #E: n/a
    #S: n/a atributo matriz es una lista
    #R: n/a
    def __init__(self):
        self.matriz = []
        self.titulo = ""
        self.limite_movimientos = 0
    
    #E: nombre_archivo
    #S: n/a actualiza los datos del objeto de Laberinto
    #R: n/a
    def cargar_mapa(self,nombre_archivo):
        self.matriz = [] #evitamos posible error
        with open(nombre_archivo,"r") as archivo:
            linea = archivo.readline().strip()
            encabezado = linea.split(";")
            self.titulo = encabezado[0]
            self.limite_movimientos = int(encabezado[1])
            for lineas in archivo:
                fila = []
                for i in lineas.strip():
                    fila += [i]
                self.matriz += [fila]
    #E: n/a
    #S: valor booleano, True si es una matriz rectangular, False sino
    #R: n/a
    def matriz_rectangular(self):
        for i in self.matriz:
            if len(i) != len(self.matriz[0]):
                return False
        return True
    
    #E: n/a
    #S: valor booleano, True si esta bordeado, False si falta una pared
    #R: n/a
    def matriz_bordes(self):
        for fil in range(len(self.matriz)):
            for col in range(len(self.matriz[0])):
                if fil == 0 or fil == len(self.matriz)-1:
                    if self.matriz[fil][col] != "#":
                        return False
                if col == 0 or col == len(self.matriz[0])-1:
                    if self.matriz[fil][col] != "#":
                        return False
        return True
    
    #E: n/a
    #S: valor booleano, True si solo hay un jugador y una boveda, False si hay demas
    #R: n/a
    def validar_boveda_jugador(self):
        jugador = 0
        boveda = 0
        for fila in self.matriz:
            for elem in fila:
                if elem == "J":
                    jugador += 1
                elif elem == "S":
                    boveda += 1
        if boveda == 1 and jugador == 1:
            return True
        else:
            return False