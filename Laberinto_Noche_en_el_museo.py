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
        matriz = []
        with open(nombre_archivo,"r") as archivo:
            linea = archivo.readline().strip()
            encabezado = linea.split(";")
            self.titulo = encabezado[0]
            self.limite_movimientos = int(encabezado[1])
            if not isinstance (encabezado,int):
                return "Error: limite de movimiento debe ser un numeroe entero"
            for lineas in archivo:
                fila = []
                for i in lineas.strip():
                    fila += [i]
                matriz += [fila]
            if self.matriz_rectangular(matriz):
                if self.matriz_bordes(matriz):
                    if self.validar_simbolos(matriz):
                        if self.validar_pieza(matriz):
                            if self.validar_boveda_jugador(matriz):
                                if self.validar_vitrina_llaves(matriz):
                                    self.guardar_matriz(matriz)
            else:
                print("Error: el nivel no cumple con los requisitos")
    #E: matriz
    #S: valor booleano, True si es una matriz rectangular, False sino
    #R: n/a
    def matriz_rectangular(self,matriz):
        for i in matriz:
            if len(i) != len(matriz[0]):
                return False
        return True
    
    #E: matriz
    #S: valor booleano, True si esta bordeado, False si falta una pared
    #R: n/a
    def matriz_bordes(self,matriz):
        for fil in range(len(matriz)):
            for col in range(len(matriz[0])):
                if fil == 0 or fil == len(matriz)-1:
                    if matriz[fil][col] != "#":
                        return False
                if col == 0 or col == len(matriz[0])-1:
                    if matriz[fil][col] != "#":
                        return False
        return True
    
    #E: matriz
    #S: valor booleano, True si solo hay un jugador y una boveda, False si hay demas
    #R: n/a
    def validar_boveda_jugador(self,matriz):
        jugador = 0
        boveda = 0
        for fila in matriz:
            for elem in fila:
                if elem == "J":
                    jugador += 1
                elif elem == "S":
                    boveda += 1
        if boveda == 1 and jugador == 1:
            return True
        else:
            return False
    #E: matriz
    #S: retorna False si encuentra una llave repetida o que una vitrina no tenga su llave
    #R:
    def validar_vitrina_llaves(self,matriz):
        puerta1 = ["A","B","C","D","E","F","G","H","I"]
        llaves1 = ["1","2","3","4","5","6","7","8","9"]
        res1 = []
        res2 = []
        for fila in matriz:
            for elem in fila:
                for n in puerta1:
                    if elem == n:
                        res1+= [elem]
                for n in llaves1:
                    if elem == n:
                        res2+= [elem]
        #se encarga de comprobar que no existan llaves repetidas
        for i in range(len(res2)):
            for n in range(i+1, len(res2)):
                if res2[i] == res2[n]:
                    return False
        #se encarga de que cada vitrina tenga su llave
        for i in range(len(puerta1)):
            if puerta1[i] in res1 and llaves1[i] not in res1:
                return False
        return True
    
    #E: matriz
    #S: True si encuentra al menos una pieza, False sino
    #R: n/a
    def validar_pieza(self,matriz):
        for fila in matriz:
            for elem in fila:
                if elem == "*":
                    return True
        return False

    #E: matriz
    #S: retorna False si un elemento de la matriz no pertenece a la lista, True caso contrario
    #R: n/a
    def validar_simbolos(self,matriz):
        simbolos = ["#", ".", "J", "S", "*", "1", "2", "3", "4", "5","6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "G", "H", "I", "T", ">", "<", "^", "v", "O", "X"]
        for fila in matriz:
            for elem in fila:
                if elem not in simbolos:
                    return False
        return True

    #E: matriz
    #S: n/a, guarda el mapa en el atributo matriz
    #R: matriz debe ser una lista
    def guardar_matriz(self, matriz):
        if isinstance(matriz,list):
            self.matriz = matriz
        else:
            print("Error: no es una matriz")

    #E: fila, columna
    #S: retorna la posicion indicada en la matriz
    #R: n/a
    def consultar_celda(self,fila,columna):
        #return self.matriz[posicion[0]][posicion[1]]
        return self.matriz[fila][columna] # de momento queda asi, no se el posible uso que tenga