import random
class Ladron:
    SIMBOLOS = "" #Atributo de clase, simbolos del archivo que crean este tipo(la base no crea ninguno)
    COLOR = "gray" #Atributo de clase, color con el que se dibujara
    #E: posicion, [fila, columna] y el simbolo
    #S: es el contructor, crea el ladron y deja self.valido en True o False
    #R: posicion debe ser una lista de dos enteros y el simbolo debe ser un str
    def __init__(self, posicion, simbolo):
        self.valido = True
        if not isinstance(posicion, list):#
            self.valido = False
            posicion = [0,0] # ponemos una posición de emergencia para que lo demás no falle
        elif len(posicion) != 2:
            self.valido = False
            posicion = [0,0]
        elif not isinstance(posicion[0], int) or not isinstance(posicion[1], int):  # si fila o columna no son enteros...
            self.valido = False
            posicion = [0, 0]
        if not isinstance(simbolo, str):         # si el símbolo no es str
            self.valido = False
            simbolo = ""                         # texto vacío de emergencia
        self.posicion = [posicion[0], posicion[1]]   # guardamos una copia de la lista, no la del que nos llamó
        self.simbolo = simbolo                   # guardamos el símbolo (sirve para dibujar al ladrón)


    #E: laberinto (un objeto laberinto) y la posicion_jugador [fila, columna]
    #S: una lista [fila, columna] con la celda a la que se quiere ir
    #R: la base no usa las entradas, cada hijo lo redefine con su propio comportamiento
    def proximo_movimiento(self, laberinto, posicion_jugador): #la pregunta que se le hace a todos los tipos de ladrones
        return [self.posicion[0], self.posicion[1]] #devuelve una copia de su posicion: "tipo se queda donde esta"


    #E: destino, [fila, columna]
    #S: True si el ladron cambio de posicion, False si el destino no es valido
    #R: destino debe ser una lsita de dos enteros
    def mover_a(self, destino): # ejecuta el movimiento que decidió proximo_movimiento
        if not isinstance(destino, list):
            return False
        if len(destino) != 2:
            return False
        if not isinstance(destino[0], int) or not isinstance(destino[1], int):
            return False
        self.posicion = [destino[0], destino[1]] #guardamos la nueva posicion (la copia)
        return True #avisamos que si se movio
    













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
        obstaculos = ["#","A","B","C","D","F","G","H","I","S",">", "<", "^", "v","O","X"]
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

        elif self.direccion == "^":
            if laberinto[self.posicion[0]-1][self.posicion[1]] in obstaculos:
                self.direccion = "v"
            else:
                self.posicion[0] -= 1

        elif self.direccion == "v":
            if laberinto[self.posicion[0]+1][self.posicion[1]] in obstaculos:
                self.direccion = "^"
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

        if not isinstance(posicion_jugador,list) or laberinto == []:#verifica que la posicion del jugador sea una lista y que el laberinto no este vacio
            return False
        if not isinstance(self.posicion,list) or len(self.posicion) != 2:#verifica que la posicion del ladron sea una lista y que tenga 2 elementos
            return False
        if not isinstance(posicion_jugador,list) or len(posicion_jugador) != 2:#verifica que la posicion del jugador sea una lista y que tenga 2 elementos
            return False
        if not isinstance(self.posicion[0], int) or not isinstance(self.posicion[1], int):#verifica que la posicion del ladron sea una lista y que tenga 2 elementos
            return False
        if not isinstance(posicion_jugador[0], int) or not isinstance(posicion_jugador[1], int):#verifica que la posicion del jugador sea una lista y que tenga 2 elementos
            return False

        if not isinstance(laberinto[0],list) or laberinto[0] == []:#verifica que la primera fila del laberinto sea una lista y que no este vacia
            return False

        
       
        #si hay otro ladron en medio debo contarlo como obstaculo?
        obstaculos = ["#","A","B","C","D","F","G","H","I"]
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
    VITRINAS = "ABCDFGHI" #Atributo de clase, la letras de las vitrinas
    #E: n/a
    #S: n/a el constructor, crea el laberinto vacio
    #R: n/a
    def __init__(self):
        self.matriz = [] #el terreno del mapa lista de listas
        self.titulo = ""  #nombre del nivel
        self.limite_movimientos = 0 #límite de movimientos del nivel
        self.ladrones = [] #lista de objetos Ladron (se llenará al cargar el mapa)
        self.elementos = [] #lista de objetos Elemento (se llenará al cargar el mapa)
        self.inicio_jugador = [0, 0] #[fila, columna] donde empieza el jugador

    #E: nombre_archivo
    #S: n/a actualiza los datos del objeto de Laberinto
    #R: n/a
    def cargar_mapa(self,nombre_archivo):
        if not isinstance(nombre_archivo,str):
            return False
        
        self.matriz = [] #evitamos posible error
        try:
            with open(nombre_archivo,"r", encoding="utf-8") as archivo:
                #leer la cabecera
                linea = archivo.readline().strip()
                encabezado = linea.split(";")

                if len(encabezado) != 2:
                    print("Error: encabezado no cumple con los requisitos")
                    return False
                    
                self.titulo = encabezado[0]
                texto_limite = encabezado[1]
                # Validar que el límite no esté vacío.
                if texto_limite == "":
                    print("Error: el límite de movimiento no puede estar vacío")
                    return False

                for caracter in texto_limite:
                    if caracter not in "0123456789":
                        print("Error: el límite de movimiento debe ser un número entero")
                        return False

                self.limite_movimientos = int(texto_limite)

                if self.limite_movimientos <= 0:
                    print("Error: el limite debe ser mayor a cero")
                    return False

                matriz = []

                for linea in archivo:
                    fila = []
                    for caracter in linea.strip():
                        fila.append(caracter)
                    if fila != []:
                        matriz.append(fila)

                if self.matriz_rectangular(matriz) == False:
                    print("Error: la matriz no es rectangular")
                    return False

                if self.matriz_bordes(matriz) == False:
                    print("Error: la matriz no esta bordeada")
                    return False

                if self.validar_simbolos(matriz) == False:
                    print("Error: la matriz contiene símbolos no válidos")
                    return False

                if self.validar_pieza(matriz) == False:
                    print("Error: la matriz no cumple con los requisitos de la pieza")
                    return False

                if self.validar_boveda_jugador(matriz) == False:
                    print("Error: la matriz no cumple con los requisitos de boveda y jugador")
                    return False

                if self.validar_vitrina_llaves(matriz) == False:    
                    print("Error: la matriz no cumple con los requisitos de vitrinas y llaves")
                    return False

                self.guardar_matriz(matriz)

                return True
        except FileNotFoundError:
            print("Error: el archivo no existe")
            return False
    #E: matriz
    #S: valor booleano, True si es una matriz rectangular, False sino
    #R: n/a
    def matriz_rectangular(self,matriz):
        if not isinstance(matriz,list):
            return False
        if matriz == []:
            return False
        if not isinstance(matriz[0], list):#verifica que la primera fila sea una lista
            return False
        if matriz[0] == []:#verifica que la primera fila no este vacia
            return False
        for i in range(len(matriz)):
            if not isinstance(matriz[i], list):#verifica que cada fila sea una lista
                return False
            if len(matriz[i]) != len(matriz[0]):
                return False
        return True
    
    #E: matriz
    #S: valor booleano, True si esta bordeado, False si falta una pared
    #R: n/a
    def matriz_bordes(self,matriz):
        if self.matriz_rectangular(matriz) == False:#verifica que la matriz sea rectangular
            return False
        
        ultima_fila = len(matriz)-1
        ultima_columna = len(matriz[0])-1

        for j in range(len(matriz[0])):#verifica que la primera y ultima fila sean "#"
            if matriz[0][j] != "#":
                return False
            if matriz[ultima_fila][j] != "#":
                return False
            
        for i in range(len(matriz)):#verifica que la primera y ultima columna sean "#"
            if matriz[i][0] != "#":
                return False
            if matriz[i][ultima_columna] != "#":
                return False

        return True
    
    #E: matriz
    #S: valor booleano, True si solo hay un jugador y una boveda, False si hay demas
    #R: La matriz debe ser una lista rectangular no vacía
    def validar_boveda_jugador(self,matriz):

        if not self.matriz_rectangular(matriz):#verifica que la matriz sea rectangular
            return False
        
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
    #R: La matriz debe ser una lista rectangular no vacía
    def validar_vitrina_llaves(self,matriz):
        if not self.matriz_rectangular(matriz):
            return False
        puerta1 = ["A","B","C","D","F","G","H","I"]
        llaves1 = ["1","2","3","4","5","6","7","8"]
        res1 = []
        res2 = []
        for fila in matriz:
            for elem in fila:
                    if elem in puerta1:
                        res1+= [elem]
                    if elem in llaves1:
                        res2+= [elem]
        #se encarga de comprobar que no existan llaves repetidas
        for i in range(len(res2)):
            for j in range(i+1, len(res2)):
                if res2[i] == res2[j]:
                    return False
        #se encarga de que cada vitrina tenga su llave
        for i in range(len(puerta1)):
            if puerta1[i] in res1 and llaves1[i] not in res2:
                return False
        return True
    
    #E: matriz
    #S: True si encuentra al menos una pieza, False sino
    #R: La matriz debe ser una lista rectangular no vacía
    def validar_pieza(self,matriz):
        if not self.matriz_rectangular(matriz):
            return False
        
        for fila in matriz:
            for elem in fila:
                if elem == "*":
                    return True
        return False

    #E: matriz
    #S: retorna False si un elemento de la matriz no pertenece a la lista, True caso contrario
    #R: La matriz debe ser una lista rectangular no vacía
    def validar_simbolos(self,matriz):
        
        if not self.matriz_rectangular(matriz):
            return False
        
        simbolos = ["#", ".", "J", "S", "*", "1", "2", "3", "4", "5", "6", "7", "8", "A", "B", "C", "D", "E", "F", "G", "H", "I", "T", ">", "<", "^", "v", "O", "X"]
        for fila in matriz:
            for elem in fila:
                if elem not in simbolos:
                    return False
        return True

    #E: matriz
    #S: n/a, guarda el mapa en el atributo matriz
    #R: matriz debe ser una lista
    def guardar_matriz(self, matriz):
        if self.matriz_rectangular(matriz) == False:
            return False
        
        self.matriz = matriz

        return True


    #E: fila, columna
    #S: retorna la posicion indicada en la matriz
    #R: La matriz debe ser una lista rectangular no vacía
    def consultar_celda(self,fila,columna):
        if not isinstance(fila,int) or not isinstance(columna,int):
            return False
        
        if self.matriz_rectangular(self.matriz) == False:
            return False

        if fila < 0 or fila >= len(self.matriz) or columna < 0 or columna >= len(self.matriz[0]):#verifica que la fila y columna esten dentro de los limites de la matriz
            return False
    
        #return self.matriz[posicion[0]][posicion[1]]
        return self.matriz[fila][columna] # de momento queda asi, no se el posible uso que tenga








    #E: fila y columna (enteros)
    #S: True si la celda existe dentro de la matriz, False si no
    #R: fila y columna deben ser enteros; el mapa debe estar cargado
    def dentro_de_limites(self, fila, col):
        if not isinstance(fila, int) or not isinstance(col, int):   # validamos las entradas: deben ser enteros
            return False
        if self.matriz == []:                    # si no hay mapa cargado, ninguna celda existe
            return False
        if fila < 0 or fila >= len(self.matriz):                    # fila negativa o pasada del final
            return False
        if col < 0 or col >= len(self.matriz[0]):                   # columna negativa o pasada del final
            return False
        return True                              # pasó todas las pruebas: la celda existe

    #E: fila y columna (enteros)
    #S: True si es pared (o si está fuera del mapa), False si se puede pisar
    #R: fila y columna deben ser enteros
    def es_pared(self, fila, col):
        if not self.dentro_de_limites(fila, col):               # lo que está fuera del mapa cuenta como pared
            return True                          # nadie puede ir ahí, igual que a una pared
        return self.matriz[fila][col] == "#"     # compara el símbolo y devuelve True o False

    #E: fila y columna (enteros)
    #S: True si la celda es la bóveda, False si no
    #R: fila y columna deben ser enteros
    def es_boveda(self, fila, col):
        if not self.dentro_de_limites(fila, col):               # fuera del mapa no hay bóveda
            return False
        return self.matriz[fila][col] == "S"     # la bóveda se escribe S en el archivo

    #E: fila y columna (enteros)
    #S: True si hay una vitrina cerrada en la celda, False si no
    #R: fila y columna deben ser enteros
    def es_vitrina_cerrada(self, fila, col):
        if not self.dentro_de_limites(fila, col):               # fuera del mapa no hay vitrina
            return False
        return self.matriz[fila][col] in Laberinto.VITRINAS      # True si la letra está en ABCDFGHI

    #E: fila y columna (enteros)
    #S: True si algún ladrón está en esa celda, False si no
    #R: fila y columna deben ser enteros
    def hay_ladron_en(self, fila, col):
        if not isinstance(fila, int) or not isinstance(col, int):   # validamos las entradas
            return False
        for ladron in self.ladrones:             # recorremos cada ladrón de la lista
            if ladron.posicion[0] == fila and ladron.posicion[1] == col:   # ¿está en esa fila y columna?
                return True                      # encontramos uno: respondemos que sí
        return False                             # ninguno coincidió: no hay ladrón

    