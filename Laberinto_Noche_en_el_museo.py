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

    #E: valor, es cualquier dato
    #S: true si valor es una lista de dos enteros [fila, columna], false si no
    #R: ninguna
    def posicion_valida(self, valor):
        if not isinstance(valor, list):
            return False
        if len(valor) != 2:
            return False
        if not isinstance(valor[0], int) or not isinstance(valor[1], int):
            return False
        return True #paso las 3 pruebas



    #E: laberinto, fila y columna d ela celda destino
    #S: True si el patrullero no puede entrar en esa celsa, False si puede
    #R: laberinto debe ser un Laberinto
    def esta_bloqueado(self, laberinto, fila, col): 
        if not isinstance(laberinto, Laberinto): #validamos que de verdad sea un Laberinto
            return True #no avanza
        if laberinto.es_pared(fila, col): #hay una pared?
            return True
        if laberinto.es_vitrina_cerrada(fila, col): #hay una vitrina cerrada?
            return True
        if laberinto.es_boveda(fila, col): #es la bovedad?
            return True
        if laberinto.hay_ladron_en(fila, col): #hay otro ladron?
            return True
        return False #ninguna de las cuatro, puede avanzar
    
    





class Patrullero(Ladron): #hereda de ladron, ya tiene posicion, simbolo y mover_a
    SIMBOLOS = "<>^v" # atributo de clase, los 4 simbolos que crean un patrullero
    COLOR ="red" #atributo de clase, se dibujan en rojo
    CAMBIOS_FILA = [0,0,-1,1] #cuanto cambia la fila para "<", ">", "^", "v" en ese orden
    CAMBIOS_COL = [-1,1,0,0] #cuanto cambia la columna para "<", ">", "^", "v"

    #E: posicion [fila, columna] y simbolo, "<", ">", "^", "v"
    #S: n/a es el contructor, crea el patruyero con su direccion segun el simbolo 
    #R: la misma que Ladron
    def __init__(self, posicion, simbolo):
        super().__init__(posicion, simbolo) #ladron guarda posicion y simbolo (la herencia)
        self.cambio_fila = 0 #direccion vertical, 0 = no se mueve en vertical
        self.cambio_col = 0 #direccion horizontal, 0 = no se mueve en horizontal
        for i in range(len(Patrullero.SIMBOLOS)): #recorremos las 4 posiciones de "<>^v"
            if Patrullero.SIMBOLOS[i] == simbolo:
                self.cambio_fila = Patrullero.CAMBIOS_FILA[i] #tomamos el cambio de fila de esa posicion
                self.cambio_col = Patrullero.CAMBIOS_COL[i] #y el cambio de columna de esa posicion



    #E: no entra nada
    #S: el patrullero da la vuelta, invierte la direccion y cambia su simbolo
    #R: nada
    def invertir(self):
        self.cambio_fila = -self.cambio_fila #invierte el signo, si iba +1 ahora seria -1 o viseversa
        self.cambio_col = -self.cambio_col # igual para columna, si fuera un 0, seguiria igual porque 0 no es positivo ni negativo
        for i in range(len(Patrullero.SIMBOLOS)): #buscamos el simbolo de la direccion nueva
            if Patrullero.CAMBIOS_FILA[i] == self.cambio_fila and Patrullero.CAMBIOS_COL[i] == self.cambio_col:
                self.simbolo = Patrullero.SIMBOLOS[i] #lo guardamos, asi se dibuja para el otro lado





    #E: laberinto y posicion_jugador
    #S: [fila, columna] de la celda a la que puede ir, la de adelante o no se mueve porque dio la vuelta
    #R: el laberinto debe ser Laberinto
    def proximo_movimiento(self, laberinto, posicion_jugador):
        if not isinstance(laberinto, Laberinto): #validamos la entrada
            return[self.posicion[0], self.posicion[1]] #entrdada invalida, se queda donde esta
        fila = self.posicion[0] + self.cambio_fila #fila de la celda de adelante
        col = self.posicion[1] + self.cambio_col #columna de la celda de adelante
        if self.esta_bloqueado(laberinto, fila, col):  #no puede ir a esa celda?
            self.invertir() #da la vuelta
            return[self.posicion[0],self.posicion[1]] #y se queda en su lugar
        return [fila, col]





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

class Vigilante(Ladron): #hereda de Ladron, tiene posiciion, simbolo, mover_a y posicion valida

    SIMBOLO = "O" #atributo de clase, el simbolo del vigilante
    COLOR = "purple" #atributo de clase, se dibuja de morado


    #E: posicion y simbolo
    #S: el contructor, cera al vigilante
    #R: las mismas del Ladron
    def __init__(self, posicion, simbolo):
        super().__init__(posicion, simbolo) #ladron guarda la posicion y simbolo, la herencia




    #E: numero (un entero)
    #S: 1 si es positivo, -1 si es negativo, 0 si es cero
    #R: numero debe ser un entero
    def signo(self, numero):
        if not isinstance(numero, int):          # validamos, debe ser entero
            return 0                             # entrada inválida, "ninguna dirección"
        if numero > 0:                           # positivo, hay que avanzar hacia números mayores
            return 1
        if numero < 0:                           # negativo, hay que avanzar hacia números menores
            return -1
        return 0                                 # cero, ya está en esa línea




    #E: laberinto y posicion_jugador [fila, columna]
    #S: True si el jugador está en su fila o columna sin pared ni vitrina cerrada en medio
    #R: laberinto debe ser un Laberinto y posicion_jugador una lista de dos enteros
    def ve_al_jugador(self, laberinto, posicion_jugador):
        if not isinstance(laberinto, Laberinto):             # validamos el laberinto
            return False
        if not self.posicion_valida(posicion_jugador):       # validamos la posición (método heredado de Ladron)
            return False
        dif_fila = posicion_jugador[0] - self.posicion[0]    # cuántas filas lo separan del jugador
        dif_col = posicion_jugador[1] - self.posicion[1]     # cuántas columnas lo separan del jugador
        if dif_fila != 0 and dif_col != 0:                   # si difieren en fila Y en columna, no están alineados
            return False                                     # no lo ve
        if dif_fila == 0 and dif_col == 0:                   # si no difieren en nada, están en la misma celda
            return False                                     # no hay nada que ver ni a dónde avanzar
        paso_fila = self.signo(dif_fila)                     # hacia dónde avanzar en fila, -1, 0 o 1
        paso_col = self.signo(dif_col)                       # hacia dónde avanzar en columna, -1, 0 o 1
        fila = self.posicion[0] + paso_fila                  # primera celda que hay entre él y el jugador
        col = self.posicion[1] + paso_col
        while fila != posicion_jugador[0] or col != posicion_jugador[1]:   # mientras no lleguemos a la celda del jugador
            if laberinto.es_pared(fila, col):                # una pared tapa la vista
                return False
            if laberinto.es_vitrina_cerrada(fila, col):      # una vitrina cerrada también
                return False
            fila += paso_fila                                # avanzamos una celda hacia el jugador (fila = fila + paso_fila)
            col += paso_col
        return True                                          # llegamos al jugador sin obstáculos, lo ve

    #E: laberinto y posicion_jugador [fila, columna]
    #S: [fila, col] de la celda a la que quiere ir, una celda hacia el jugador si lo ve, o la propia si no
    #R: laberinto debe ser un Laberinto y posicion_jugador una lista de dos enteros
    def proximo_movimiento(self, laberinto, posicion_jugador):
        if not isinstance(laberinto, Laberinto):             # validamos el laberinto
            return [self.posicion[0], self.posicion[1]]      # entrada inválida, se queda donde está
        if not self.posicion_valida(posicion_jugador):       # validamos la posición del jugador
            return [self.posicion[0], self.posicion[1]]
        if not self.ve_al_jugador(laberinto, posicion_jugador):   #lo ve?
            return [self.posicion[0], self.posicion[1]]      # no lo ve, se queda quieto
        fila = self.posicion[0] + self.signo(posicion_jugador[0] - self.posicion[0])   # una celda hacia el jugador en fila
        col = self.posicion[1] + self.signo(posicion_jugador[1] - self.posicion[1])    # y en columna, una de las dos suma 0
        return [fila, col] 

    

class Errante(Ladron):
    SIMBOLOS = "X" # atributo de clase, símbolo "X" crea un Errante
    COLOR = "orange" # atributo de clase, se dibuja en naranja
    CAMBIOS_FILA = [-1, 1, 0, 0] # cuánto cambia la fila para, arriba, abajo, izquierda, derecha
    CAMBIOS_COL = [0, 0, -1, 1]  # cuánto cambia la columna para, arriba, abajo, izquierda, derecha

    #E: posicion [fila, columna] y simbolo = "X"
    #S: es el constructor, crea el errante
    #R: las mismas que Ladron
    def __init__(self, posicion, simbolo):
        super().__init__(posicion, simbolo) # Ladron guarda posicion y simbolo

    #E: laberinto
    #S: lista con las celdas vecinas libres, cada una como [fila, columna], puede quedar vacía
    #R: laberinto debe ser un Laberinto
    def celdas_libres(self, laberinto):
        libres = [] # aquí iremos guardando las celdas que sirven
        if not isinstance(laberinto, Laberinto): # validamos la entrada
            return libres # entrada inválida, devolvemos la lista vacía
        for i in range(len(Errante.CAMBIOS_FILA)): # recorremos las 4 direcciones
            fila = self.posicion[0] + Errante.CAMBIOS_FILA[i] # fila de la celda vecina
            col = self.posicion[1] + Errante.CAMBIOS_COL[i] # columna de la celda vecina
            if not self.esta_bloqueado(laberinto, fila, col): # puede entrar a esa celda?
                libres += [[fila, col]] # si, la agregamos a la lista (una lista dentro de la lista)
        return libres # devolvemos todas las que quedaron libres

    #E: laberinto y posicion_jugador
    #S: [fila, col] de una celda vecina libre elegida al azar, o la propia si no hay ninguna libre
    #R: laberinto debe ser un Laberinto
    def proximo_movimiento(self, laberinto, posicion_jugador):
        if not isinstance(laberinto, Laberinto): # validamos la entrada
            return [self.posicion[0], self.posicion[1]] # entrada invalida, se queda donde está
        libres = self.celdas_libres(laberinto) # pedimos la lista de celdas vecinas libres
        if libres == []:                     
            return [self.posicion[0], self.posicion[1]] # se queda en su lugar
        elegida = random.choice(libres) # elegimos una celda al azar de la lista
        return [elegida[0], elegida[1]] # devolvemos una copia de la celda elegida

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
    #S: True si el nivel cargo y es valido, llena matriz, ladrones, elementos e inicio_jugador, false si no cargo
    #R: el archivo debe existir y cumplir con el formato
    def cargar_mapa(self,nombre_archivo):
        if not isinstance(nombre_archivo,str):
            return False

        self.vaciar() #empezamos todo de cero

        
        try:
            with open(nombre_archivo,"r", encoding="utf-8") as archivo:
                #leer la cabecera
                linea = archivo.readline().strip() #primera linea sin espacios ni salto de linea
                encabezado = linea.split(";") #la partimos en [nombre, limite]

                if len(encabezado) != 2:
                    print("Error: encabezado no cumple con los requisitos")
                    return False
                    
                self.titulo = encabezado[0] #el nombre del nivel
                texto_limite = encabezado[1] #el limite, todavia como texto
                # Validar que el límite no esté vacío.
                if texto_limite == "":
                    print("Error: el límite de movimiento no puede estar vacío")
                    return False

                for caracter in texto_limite: #revisamos que todos sean digitos
                    if caracter not in "0123456789":
                        print("Error: el límite de movimiento debe ser un número entero")
                        return False

                self.limite_movimientos = int(texto_limite) #ahora despues de todas las pruebas lo convertimos a int

                if self.limite_movimientos <= 0: #debe ser positivo
                    print("Error: el limite debe ser mayor a cero")
                    return False

                matriz = [] #aqui armamos el mapa

                for linea in archivo:
                    fila = []
                    for caracter in linea.strip():
                        fila.append(caracter)
                    if fila != []:
                        matriz.append(fila)
                #validaciones del texto del archivo
                if self.matriz_rectangular(matriz) == False:
                    print("Error: la matriz no es rectangular")
                    return False

                if self.matriz_bordes(matriz) == False:
                    print("Error: la matriz no esta bordeada")
                    return False

                if self.validar_simbolos(matriz) == False:
                    print("Error: la matriz contiene símbolos no válidos")
                    return False

                if self.validar_boveda_jugador(matriz) == False:
                    print("Error: la matriz no cumple con los requisitos de boveda y jugador")
                    return False

                self.extraer_objetos(matriz) #creamos los ladrones y elementos, la matriz queda con solo pared, piso, puertas

                #validaciones que necesitan los objetos ya creados
                if self.validar_pieza() == False:
                    print("Error: la matriz no cumple con los requisitos de la pieza")
                    self.vaciar() #el nivel no sirve, no se puede dejar objetos a medias
                    return False

                if self.validar_vitrina_llaves(matriz) == False:    
                    print("Error: la matriz no cumple con los requisitos de vitrinas y llaves")
                    self.vaciar()
                    return False

                self.guardar_matriz(matriz) #todo en orden, guardamos el tablero
                return True
            
        except FileNotFoundError: #si el archivo no existe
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
        
        llaves = []
        for elemento in self.elementos:
            numero = elemento.numero_de_llave()
            if numero > 0:
                if numero in llaves:
                    return False
            llaves += [numero]

        for i in range(len(Laberinto.VITRINAS)):
            letra = Laberinto.VITRINAS[i]
            numero = i + 1
            for fila in matriz:
                if letra in fila:
                    if numero not in llaves:
                        return False
        return True
    
    #E: matriz
    #S: True si encuentra al menos una pieza, False sino
    #R: La matriz debe ser una lista rectangular no vacía
    def validar_pieza(self):
        for elemento in self.elementos:
            if elemento.requerido():  #le preguntamos a cada uno, eres obligatorio?
                return True #con solo uno que lo sea basta

        return False

    #E: matriz
    #S: retorna False si un elemento de la matriz no pertenece a la lista, True caso contrario
    #R: La matriz debe ser una lista rectangular no vacía
    def validar_simbolos(self,matriz):
        
        if not self.matriz_rectangular(matriz):
            return False

        validos = self.simbolos_validos() #le pedimos al propio laberinto la lista de permitidos
        
        for fila in matriz:
            for elem in fila:
                if elem not in validos:
                    return False
        return True #todos validos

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
        
        if not self.dentro_de_limites(fila, columna):
            return False
        #return self.matriz[posicion[0]][posicion[1]]
        return self.matriz[fila][columna] #sirve para dibujar, devolvemos el simbolo que hay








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




    #E: 
    #S: True, deja el laberinto vacio
    #R:
    def vaciar(self):
        self.matriz = [] #sin tablero
        self.ladrones = [] #sin ladrones
        self.elementos = [] #sin elementos
        self.inicio_jugador = [0,0] #posicion inicial por default
        return True


    #E: simbolo un str, y posicion [fila, columna]
    #S: un objeto de la subclase de ladron que declara ese simbolo, o False si ninguna lo declara
    #R: simbolo debe ser str de 1 de largo y la posicion una lista
    def crear_ladron(self, simbolo, posicion):
        if not isinstance(simbolo, str): #validamos el simbolo
            return False
        if len(simbolo) != 1: #debe ser exactamente 1 caracter
            return False
        if not isinstance(posicion, list): #validar la posicion
            return False
        for clase in Ladron.__subclasses__(): #recorremos todos los hijos de Ladron [Patrullero, Vigilante, Errante]
            if simbolo in clase.SIMBOLOS: #este hijo declara ese simbolo? tipo "<" in Patrullero.SIMBOLOS? SI ESTARIA
                return clase(posicion, simbolo) #si esta, creamos un objeto es esa clase
        return False #ninguna lo declaro, no es un ladron
    


    #E: simbolo str y posicion [fila, columna]
    #S: un objeto de la subclase de Elemento que declara ese símbolo, o False si ninguna lo declara
    #R: simbolo debe ser un str de longitud 1 y posicion una lista
    def crear_elemento(self, simbolo, posicion):
        if not isinstance(simbolo, str): # mismas validaciones que crear_ladron
            return False
        if len(simbolo) != 1:
            return False
        if not isinstance(posicion, list):
            return False
        for clase in Elemento.__subclasses__(): # ahora recorremos los hijos de Elemento
            if simbolo in clase.SIMBOLOS: # este hijo declara ese símbolo?
                return clase(posicion, simbolo) # si esta, creamos un objeto de ESA clase
        return False  # ninguna lo declara, no es un elemento

    #E: n/a
    #S: texto con todos los símbolos permitidos en un archivo de nivel
    #R: n/a
    def simbolos_validos(self):
        validos = "#.JS" + Laberinto.VITRINAS # símbolos del terreno: pared, piso, jugador, bóveda y vitrinas
        for clase in Ladron.__subclasses__(): # sumamos los símbolos de cada tipo de ladrón
            validos += clase.SIMBOLOS
        for clase in Elemento.__subclasses__(): # y los de cada tipo de elemento
            validos += clase.SIMBOLOS
        return validos # validos seria tipo "#.JSABCDFGHI><^v*123456789TE" algo asi

    #E: matriz, la lista rectangular ya valida
    #S: true, llena self.ladrones, self.elementos y self.jugador y deja "." en esas posiciones
    #R: la matriz debe ser rectangular
    def extraer_objetos(self, matriz):
        if not self.matriz_rectangular(matriz): #validamos la matriz
            return False
        self.ladrones = []
        self.elementos = []
        for i in range(len(matriz)):
            for j in range(len(matriz[i])):
                simbolo = matriz[i][j] # el símbolo de esta celda
                if simbolo == "J": # la J no es un objeto: solo marca dónde empieza el jugador
                    self.inicio_jugador = [i, j] # guardamos su posición inicial
                    matriz[i][j] = "."  # y dejamos piso libre
                else:
                    ladron = self.crear_ladron(simbolo, [i, j]) # le pedimos a la fábrica de ladrones
                    if ladron is not False: # creó algo?
                        self.ladrones += [ladron]  # si, lo guardamos en la lista
                        matriz[i][j] = "."  # y la celda queda como piso
                    else:
                        elemento = self.crear_elemento(simbolo, [i, j])  # si no era ladrón, probamos con la de elementos
                        if elemento is not False: # creó algo?
                            self.elementos += [elemento] # si, lo guardamos
                            matriz[i][j] = "." # y la celda queda como piso
        return True




    #E: fila y columna
    #S: el numero de la llave que abre la vitrina de esa celda, 0 si en esa celda hay vitrina
    #R: fila y columna deben ser enteros
    def numero_de_vitrina(self, fila, col):
        if isinstance(fila, int) or not isinstance(col, int):
            return 0
        if not self.dentro_de_limites(fila, col): #si la celda no existe
            return 0
        simbolo = self.matriz[fila][col]
        for i in range(len(Laberinto.VITRINAS)):
            if Laberinto.VITRINAS[i] == simbolo:
                return i + 1
        return 0 #ninguna coincidio


    #E: fila y columna
    #S: true si habia una vitrina cerrada y quedo abierta, false si no
    #R: fila y columna debe ser enteros
    def abrir_vitrina(self, fila, col):
        if not self.es_vitrina_cerrada(fila, col):
            return False
        self.matriz[fila][col] = "." #la celda pasa a ser un piso libre
        return True 


    #E: fila y columna
    #S: el objeto Elemento que esta en la celda, o false si no hay ninguno
    #R: fila y columna debe ser enteros
    def elemento_en(self, fila, col):
        if not isinstance(fila, int) or not isinstance(col, int):
            return False
        for elemento in self.elementos: #recorremos los elementos del nivel
            if elemento.posicion[0] == fila and elemento.posicion[1] == col: #esta en esa celda
                return elemento #retornamos el elemnto

        return False #ninguno estaba ahi

    #E: elemento, un objero de Elementos
    #S: True si el elemento estaba en la lista y se quito, false si no
    #R: elemento debe ser un Elemento
    def quitar_elemento(self, elemento):
        if not isinstance(elemento, Elemento):
            return False
        nuevos = [] #la listab de elementos que se quedan
        encontrado = False #bandera
        for ele in self.elementos:
            if ele == elemento: # es exactamente ese objeto
                encontrado = True
            else:
                nuevos += [ele] #cualquier otro se queda
        self.elementos = nuevos #remplazamos la lista de elementos por la nueva
        return encontrado







class Elemento: #clase base, el molde comun de todos los elementos
    SIMBOLOS = "" #atributo de clase, simbolos del archivo que crean este tipo(la base no crea ninguno)
    COLOR = "gray" #atributo de clase, color con el que se dibuja el elemento



    #E: posicion [fila, columna] y el simbolo
    #S: es el constructor, crea el elemento y deja self.valido en true o false
    #R: posicion debe ser una lista de dos enteros y simbolo debe ser un str
    def __init__(self, posicion, simbolo): #se ejecuta solo al crear un elemento
        self.valido = True #empezamos suponiendo que los datos son correctos
        if not isinstance(posicion, list):
            self.valido = False #los datos no sirven
            posicion = [0, 0] #posición de emergencia para que lo demás no falle
        elif len(posicion) != 2: #si la lista no tiene exactamente 2 elementos
            self.valido = False
            posicion = [0, 0]
        elif not isinstance(posicion[0], int) or not isinstance(posicion[1], int):   # si fila o columna no son enteros...
            self.valido = False
            posicion = [0, 0]
        if not isinstance(simbolo, str): #si el símbolo no es texto
            self.valido = False
            simbolo = ""   # texto vacío de emergencia
        self.posicion = [posicion[0], posicion[1]] #guardamos una copia de la lista, no la del que nos llamó
        self.simbolo = simbolo 

    #E: jugador
    #S: true si le aplico su efecto al jugador, false si no, la base no hace nada
    #R: cada hijo redefine este método con su propio efecto
    def aplicar(self, jugador): #es la pregunta que se le hace a todos los elementos
        return False


    #E: n/a
    #S: True si hay que recogerlo para ganar el nivel, False si no
    #R: solo la Pieza lo redefine para responder True
    def requerido(self):
        return False # por defecto, un elemento no es obligatorio

    #E: n/a
    #S: el número de llave que representa; 0 si no es una llave
    #R: solo la Llave lo redefine
    def numero_de_llave(self):
        return 0 # por defecto, un elemento no es una llave


class Pieza(Elemento): #ya tiene posicion, simbolo y las tres preguntas
    SIMBOLOS = "*" #atributo de clase, el símbolo "*" crea una Pieza
    COLOR = "gold" #atributo de clase, se dibuja en dorado

    #E: posicion [fila, columna] y simbolo "*"
    #S: es el constructor, crea la pieza
    #R: las mismas que Elemento
    def __init__(self, posicion, simbolo):
        super().__init__(posicion, simbolo) #Elemento guarda posicion y simbolo

    #E: jugador, un objeto Jugador
    #S: le suma una pieza recuperada al jugador, True si lo logró, False si no
    #R: jugador debe ser un Jugador
    def aplicar(self, jugador):
        if not isinstance(jugador, Jugador): #validamos que nos pasaron un Jugador de verdad
            return False
        return jugador.sumar_pieza() # le pedimos al jugador que cuente una pieza más

    #E: n/a
    #S: True, las piezas son lo que hay que recuperar para ganar
    #R: ninguna
    def requerido(self):
        return True #redefine la respuesta de la base


class Llave(Elemento):
    SIMBOLOS = "123456789" #atributo de clase, cualquier dígito del 1 al 9 crea una Llave
    COLOR = "goldenrod" #atributo de clase, se dibuja en dorado oscuro

    #E: posicion [fila, columna] y simbolo¿ un dígito del 1 al 9
    #S: es el constructor, crea la llave
    #R: las mismas que Elemento
    def __init__(self, posicion, simbolo):
        super().__init__(posicion, simbolo)

    #E: n/a
    #S: el número de la llave (el entero que representa su símbolo), 0 si el símbolo no es válido
    #R: ninguna
    def numero_de_llave(self):
        if len(self.simbolo) != 1: # ¿un símbolo vacío o largo no es una llave válida
            return 0
        if self.simbolo not in Llave.SIMBOLOS: #tiene que ser uno de los dígitos permitidos
            return 0
        return int(self.simbolo) # int()"3" en el número 3

    #E: jugador
    #S: agrega el número de esta llave al inventario del jugador, True si lo logró, False si no
    #R: jugador debe ser un Jugador
    def aplicar(self, jugador):
        if not isinstance(jugador, Jugador):
            return False
        return jugador.agregar_llave(self.numero_de_llave()) #al inventario va el número, no el símbolo


class Reloj(Elemento):
    SIMBOLOS = "T" # atributo de clase, la "T" crea un Reloj
    COLOR = "green" # atributo de clase, se dibuja en verde 
    MOVIMIENTOS_EXTRA = 10 #atributo de clase, cuántos movimientos regala (un solo lugar para cambiarlo)

    #E: posicion [fila, columna] y simbolo "T"
    #S: es el constructor, crea el reloj
    #R: las mismas que Elemento
    def __init__(self, posicion, simbolo):
        super().__init__(posicion, simbolo)

    #E: jugador
    #S: le suma 10 movimientos al jugador, True si lo logró, False si no
    #R: jugador debe ser un Jugador
    def aplicar(self, jugador):
        if not isinstance(jugador, Jugador):
            return False
        return jugador.sumar_movimientos(Reloj.MOVIMIENTOS_EXTRA) #los 10 salen del atributo de clase


class Escudo(Elemento):
    SIMBOLOS = "E" #atributo de clase, la "E" crea un Escudo
    COLOR = "blue" #atributo de clase, se dibuja en azul

    #E: posicion [fila, columna] y simbolo "E"
    #S: es el constructor, crea el escudo
    #R: las mismas que Elemento
    def __init__(self, posicion, simbolo):
        super().__init__(posicion, simbolo)

    #E: jugador 
    #S: le suma un escudo al jugador, True si lo logró, False si no
    #R: jugador debe ser un Jugador
    def aplicar(self, jugador):
        if not isinstance(jugador, Jugador):
            return False
        return jugador.agregar_escudo() #el jugador anota que tiene un escudo más






class Jugador:  # el vigilante nocturno, guarda su estado
    #E: posicion [fila, columna] y movimientos cuántos movimientos tiene
    #S: es el constructor, crea al jugador y deja self.valido en True o False
    #R: posicion debe ser una lista de dos enteros y movimientos un entero
    def __init__(self, posicion, movimientos):
        self.valido = True #suponemos que los datos son correctos
        if not isinstance(posicion, list): #misma validación de posición que en Ladron y Elemento
            self.valido = False
            posicion = [0, 0]
        elif len(posicion) != 2:
            self.valido = False
            posicion = [0, 0]
        elif not isinstance(posicion[0], int) or not isinstance(posicion[1], int):
            self.valido = False
            posicion = [0, 0]
        if not isinstance(movimientos, int): #los movimientos deben ser un entero
            self.valido = False
            movimientos = 0
        self.posicion = [posicion[0], posicion[1]] #dónde está ahora (copia)
        self.posicion_inicial = [posicion[0], posicion[1]] #dónde empezó, a donde regresa si un escudo lo salva
        self.inventario = [] #números de las llaves que tiene
        self.escudos = 0 #cuántos escudos tiene
        self.piezas = 0 #cuántas piezas a recolectado
        self.movimientos_restantes = movimientos #cuántos movimientos le quedan
        self.mensaje = ""

    #E: n/a
    #S: True, suma una pieza recuperada
    #R: ninguna
    def sumar_pieza(self):
        self.piezas += 1  #una pieza más
        return True

    #E: numero, el número de la llave
    #S: True si la agregó al inventario, False si el dato no es válido
    #R: numero debe ser un entero
    def agregar_llave(self, numero):
        if not isinstance(numero, int): #validamos la entrada
            return False
        self.inventario += [numero] #agregamos el número al inventario
        return True

    #E: cantidad, cuántos movimientos sumar
    #S: True si los sumó, False si el dato no es válido
    #R: cantidad debe ser un entero
    def sumar_movimientos(self, cantidad):
        if not isinstance(cantidad, int): #validamos la entrada
            return False
        self.movimientos_restantes += cantidad #sumamos a lo que le queda
        return True

    #E: n/a
    #S: True, suma un escudo
    #R: ninguna
    def agregar_escudo(self):
        self.escudos += 1 #un escudo más
        return True


    #E: el numero de una llave
    #S: true si tiene esa llave en el inventario, False si no
    #R: numero debe ser un entero
    def tiene_llave(self, numero):
        if not isinstance(numero, int):
            return False #validamos entrada
        for llave in self.inventario: #recorremos las llaves que tiene
            if llave == numero:
                return True
        return False #no esta en el invemtario


    #E: el numero de la llave que se usa
    #S: ture si la tenia y se consumio, false si no la tenia
    #R: numero debe ser int
    def gastar_llave(self, numero):
        if not isinstance(numero, int):
            return False #validamos entrada
        if not self.tiene_llave(numero): #si no la tiene no se puede gastar
            return False
        nuevo = [] #el inventario nuevo sin la llave
        for llave in self.inventario: #recorremos el inventario actual
            if llave != numero:
                nuevo += [llave]
        self.inventario = nuevo #guardamos el inventario sin la llave consumida
        return True


    #E: n/a
    #S: True si tenía un escudo y se consumió, False si no tenía
    #R: ninguna
    def usar_escudo(self):
        if self.escudos <= 0: # si no tiene ninguno
            return False 
        self.escudos -= 1 #consume uno
        return True

    #E: n/a
    #S: True, descuenta un movimiento de los que le quedan
    #R: ninguna
    def gastar_movimiento(self):
        self.movimientos_restantes -= 1
        return True

    #E: n/a
    #S: True, devuelve al jugador a la posición donde empezó el nivel
    #R: ninguna
    def volver_al_inicio(self):
        self.posicion = [self.posicion_inicial[0], self.posicion_inicial[1]] # una copia de su posición inicial
        return True

    #E: laberinto, cambio_fila y cambio_col 
    #S: True si el jugador se movió, False si el movimiento no es válido (deja el motivo en self.mensaje)
    #R: laberinto debe ser un Laberinto y los cambios enteros
    def intentar_mover(self, laberinto, cambio_fila, cambio_col):
        self.mensaje = "" # borramos cualquier mensaje del intento anterior
        if not isinstance(laberinto, Laberinto): # validamos el laberinto
            return False
        if not isinstance(cambio_fila, int) or not isinstance(cambio_col, int): # y los cambios
            return False
        fila = self.posicion[0] + cambio_fila # fila de la celda a la que quiere ir
        col = self.posicion[1] + cambio_col # columna de la celda a la que quiere ir
        if laberinto.es_pared(fila, col):  # pared o fuera del mapa, no se puede
            return False
        if laberinto.es_vitrina_cerrada(fila, col): # hay una vitrina cerrada?
            numero = laberinto.numero_de_vitrina(fila, col) # que llave necesita?
            if not self.tiene_llave(numero): # si no la tiene
                self.mensaje = "Necesitas la llave " + str(numero) + " para abrir esta vitrina"
                return False # no puede entrar
            self.gastar_llave(numero) # la tiene, la llave se consume
            laberinto.abrir_vitrina(fila, col) # y la vitrina se abre (la celda queda libre)
        self.posicion = [fila, col] # el movimiento procede, nueva posición
        return True

    #E: laberinto 
    #S: True si había un elemento en su celda y se lo aplicó, False si no había nada
    #R: laberinto debe ser un Laberinto
    def recoger(self, laberinto):
        if not isinstance(laberinto, Laberinto): # validamos el laberinto
            return False
        elemento = laberinto.elemento_en(self.posicion[0], self.posicion[1]) # qué hay bajo mis pies?
        if elemento is False: # nada
            return False
        elemento.aplicar(self) # le pedimos que se aplique, sin saber qué tipo es
        laberinto.quitar_elemento(elemento) # y desaparece del mapa
        return True



class Partida:
    JUGANDO = "jugando"
    VICTORIA = "victoria"
    DERROTA = "derrota"

    #E:laberinto, un objeto Laberinto ya cargado y validado
    #S:es el constructor, crea el jugador y deja la partida en estado JUGANDO
    #R:laberinto debe ser un Laberinto
    def __init__(self, laberinto):
        self.valido = True #bandera
        if not isinstance(laberinto, Laberinto): #pertenece a clase Laberinto?
            self.valido = False
            laberinto = Laberinto
        self._laberinto = laberinto
        self.jugador = Jugador(laberinto.inicio_jugador, laberinto.limite_movimientos)
        if not self.jugador.valido:
            self.valida = False
        self.estado = Partida.JUGANDO
        self._mensaje = ""
        self._movimientos_hechos = 0

    #E:cambio_fila y cambio_col, enteros (-1, 0 o 1)
    #S:True si el movimiento fue válido y se jugó el turno completo, False si no
    #R:cambio_fila y cambio_col enteros, la partida debe estar en JUGANDO
    def jugar_turno(self, cambio_fila,cambio_col):
        if not self.valido: #con esto verifico si la partida esta mal construida
            return False
        if not isinstance(cambio_fila, int) or not isinstance(cambio_col,int):
            return False
        if self.estado != Partida.JUGANDO:
            return False
        self._mensaje = "" #Se limpia para actualizar el mensaje

        anterior = [self.jugador.posicion[0], self.jugador.posicion[1]]
        if not self.jugador.intentar_mover(self._laberinto, cambio_fila, cambio_col):
            self._mensaje = self.jugador.mensaje
            return False

        self.jugador.gastar_movimiento()
        self._movimientos_hechos += 1
        self.jugador.recoger(self._laberinto)
        self.en_boveda()
        if self.estado != Partida.JUGANDO:
            return True
        pre_movimiento = self.posiciones_ladrones()
        self.turno_ladrones()
        self.decide_captura(anterior, pre_movimiento)
        self.revisar_limites()
        return True

    #E:n/a
    #S:lista con la posición [fila, col] de cada ladrón, en el orden de laberinto.ladrones
    #R:n/a
    def posiciones_ladrones(self):
        posiciones = []
        for ladron in self._laberinto.ladrones:
            temp = [ladron.posicion[0], ladron.posicion[1]]
            posiciones += [temp]
        return posiciones

    #E: n/a
    #S:True, todos los ladrones ejecutan su turno en el orden de la matriz
    #R:n/a
    def turno_ladrones(self):
        for ladron in self._laberinto.ladrones:
            destino = ladron.proximo_movimiento(self._laberinto, self.jugador.posicion)
            if ladron.posicion_valida(destino):
                if self._laberinto.es_pared(destino[0], destino[1]): #copio los valores de la lista destino
                    ladron.mover_a(destino)
        return True

    #E:n/a
    #S:cantidad de piezas que faltan por recuperar 
    #R:n/a
    def piezas_pendientes(self):
        res = 0
        for elem in self._laberinto.elementos:
            if elem.requeridos():
                res += 1
        return res
    
    #E:n/a
    #S:True si el jugador está en la bóveda y actualiza estado/mensaje, False si no
    #R:n/a
    def en_boveda(self):
        fil = self.jugador.posicion[0]
        col = self.jugador.posicion[1]
        if not self._laberinto.es_boveda(fil, col): #revisa que la posicion sea boveda
            return False
        faltantes = self.piezas_pendientes()
        if faltantes == 0: #gano
            self.estado = Partida.VICTORIA
            self._mensaje = "Laberinto superado!!"
        else: #faltan objetos por recoger
            self._mensaje = "Faltan: " + str(faltantes) +" piezas por recuperar"
        return True

    #E:posicion_anterior, pre_posicion (lista de posiciones de los ladrones antes de moverse)
    #S:True si algún ladrón cayó en la celda del jugador o si hubo intercambio de posiciones, False si no
    #R:ambas entradas deben ser listas; posiciones_previas del mismo largo que laberinto.ladrones
    def hay_captura(self, posicion_anterior, pre_posicion):
        if not isinstance(posicion_anterior, list) or not isinstance(pre_posicion, list):
            return False
        if len(posicion_anterior) != 2:
            return False
        if len(pre_posicion) != len(self._laberinto.ladrones):
            return False
        for i in range(len(self._laberinto.ladrones)):
            ladron = self._laberinto.ladrones[i]
            if ladron.posicion == self.jugador.posicion:
                return True
            if ladron.posicion == posicion_anterior and pre_posicion[1] == self.jugador.posicion:
                return True
        return False

    #E:posicion_anterior, pre_posicion
    #S:True si hubo captura y se resolvió (escudo o derrota), False si no hubo captura
    #R:las mismas que hay_captura
    def decide_captura(self, posicion_anterior, pre_posicion):
        if not self.hay_captura(posicion_anterior, pre_posicion): #valida si no hay captura
            return False
        if self.jugador.usar_escudo(): #se consume el escudo
            self.jugador.volver_al_inicio()
            self._mensaje = "Escudo roto, vuelves al inicio"
        else: #no hay escudos
            self.estado = Partida.DERROTA
            self._mensaje = "Atrapado, pierdes el nivel"
        return True

    #E:n/a
    #S:True si se agotó el límite y la partida pasó a DERROTA, False si no
    #R:n/a
    def revisar_limites(self):
        if self.estado != Partida.JUGANDO: #valida si ya gano o perdio
            return False
        if self.jugador.movimientos_restantes <= 0: #verifica que queden movimientos
            self.estado = Partida.DERROTA
            self._mensaje = "Sin movimientos restantes, perdiste"
            return True
        return False

    #E:n/a
    #S:True si la partida ya terminó (victoria o derrota), False si sigue en juego
    #R:n/a
    def terminado(self):
        return self.estado != Partida.JUGANDO

    #E:n/a
    #S:True si el nivel se ganó, False si no
    #R:n/a
    def gano(self):
        return self.estado == Partida.VICTORIA
    

class Registros():
    #E:nombre_archivo, un str no vacio con el nombre del archivo de texto
    #S:es el constructor, deja la lista de registros vacia
    #R:nombre_archivo debe ser un str no vacio, si no, valido queda en False
    def __init__(self, nombre_archivo):
        self.valido = True
        if not isinstance(nombre_archivo, str) or len(nombre_archivo) == 0:
            self.valido = False
            nombre_archivo = "sin_nombre.txt"#provisional, no debe caerse
        self.nombre_archivo = nombre_archivo
        self.registros = [] # recordar, lista de registros (cada dato es una lista)

    #E:linea
    #S:una lista si la linea es valida, False si no lo es
    #R:la base no conoce el formato, cada hijo lo plantea
    def crear_registro(self, linea):
        return False

    #E:dato = lista
    #S:el texto de la línea (sin el salto de línea)
    #R:la base no conoce el formato, cada hijo lo plantea
    def formatear(self, dato):
        return ""

    #E:recibe nombre_archivo ya guardado en el objeto
    #S:True si cargo, False si el objeto no es valido
    #R:self.valido debe ser True, las líneas dañadas se descartan sin caerse
    def cargar(self):
        if not self.valido:
            return False
        self.registros = []
        archivo = open(self.nombre_archivo, "a", encoding="utf-8") #si no existe, sea crea vacío
        archivo.close()
        archivo = open(self.nombre_archivo, "r", encoding="utf-8")
        contenido = archivo.read()
        archivo.close()
        for elem in contenido.split("\n"):
            linea = elem.strip().split(";")
            datos = self.crear_registro(linea)
            if isinstance(datos, list):
                self.registros += [datos]
        return True

    #E:n/a
    #S:True si escribio el archivo completo con los registros en memoria, False si el objeto no es valido
    #R:self.valido debe ser True
    def guardar(self):
        if not self.valido:
            return False
        texto = ""
        for registro in self.registros:
            texto += self.formatear(registro) + "\n"
        archivo = open(self.nombre_archivo, "w", encoding="utf-8")
        archivo.write(texto)
        archivo.close()
        return True

    #E:texto
    #S:True si texto es un entero positivo escrito solo con digitos, False si no
    #R:texto debe ser un str no vacio
    def es_entero_positivo(self, texto):
        if not isinstance(texto, str) or len(texto) == 0:
            return False
        for elem in texto:
            if elem < "0" or elem > "9":
                return False
        return int(texto) > 0

    #E:nombre
    #S:True si sirve como nombre de jugador, False si no
    #R:no vacío y sin ";" ni saltos de línea
    def es_nombre_valido(self, nombre):
        if not isinstance(nombre, str) or len(nombre) == 0:
            return False
        if nombre[0] == " " or nombre[-1] == " ": #valida que no tenga espacios
            return False
        for elem in nombre:
            if elem == ";" or elem == "\n":
                return False
        return True


class Progreso(Registros):
    #los datos = [nombre, ultimo_nivel_superado]. Línea del archivo=nombre;nivel
    #E:n/a
    #S:es el constructor, usa el archivo progreso.txt
    #R:n/a
    def __init__(self):
        super().__init__("progreso.txt")

    #E:LINEA
    #S:[nombre, nivel] si la línea es valida, False si no
    #R:debe tener 2 campos, nombre válido y nivel entero positivo
    def crear_registro(self, linea):
        if not isinstance(linea, list) or len(linea) != 2:
            return False
        if not self.es_nombre_valido(linea[0]) or not self.es_entero_positivo(linea[1]):
            return False
        return [linea[0], int(linea[1])]

    #E:datos sebe ser [nombre, nivel]
    #S:el texto
    #R:registro debe ser una lista de dos elementos
    def formatear(self, datos):
        if not isinstance(datos, list) or len(datos) != 2:
            return ""
        return datos[0] + ";" + str(datos[1])

    #E:nombre
    #S:el ultimo nivel superado por el jugador, 0 si no tiene registro
    #R:nombre debe ser un nombre valido
    def nivel_superado(self, nombre):
        if not self.es_nombre_valido(nombre):
            return 0
        for datos in self.registros:
            if datos[0] == nombre:
                return datos[1]
        return 0

    #E:nombre y nivel que se supero
    #S:True si el progreso avanzo y se guardo, False si no hubo cambio
    #R:nombre valido y nivel entero positivo
    def registrar(self, nombre, nivel):
        if not self.es_nombre_valido(nombre):
            return False
        if not isinstance(nivel, int) or nivel <= 0:
            return False
        for datos in self.registros:
            if datos[0] == nombre:
                if nivel > datos[1]: #solo guarda nuevo progreso
                    datos[1] = nivel
                    self.guardar()
                    return True
                return False
        self.registros += [[nombre, nivel]] #guarda al nuevo jugador
        self.guardar()
        return True


class Marcas(Registros):
    #los datos sera [nivel, movimientos, nombre]. Línea del archivo = nivel;movimientos;nombre
    #E: n/a
    #S: es el constructor, usa el archivo marcas.txt
    #R: n/a
    def __init__(self):
        super().__init__("marcas.txt")

    #E:linea
    #S:retorna la lista = [nivel, movimientos, nombre] si la linea es valida, False si no
    #R: ebe tener 3 campos, nivel y movimientos enteros positivos, nombre valido
    def crear_registro(self, linea):
        if not isinstance(linea, list) or len(linea) != 3:
            return False
        if not self.es_entero_positivo(linea[0]) or not self.es_entero_positivo(linea[1]):
            return False
        if not self.es_nombre_valido(linea[2]):
            return False
        return [int(linea[0]), int(linea[1]), linea[2]]

    #E:datos
    #S:el texto "nivel;movimientos;nombre"
    #R:registro debe ser una lista de tres elementos
    def formatear(self, datos): #recordar [nivel, movimientos, nombre]
        if not isinstance(datos, list) or len(datos) != 3:
            return ""
        return str(datos[0]) + ";" + str(datos[1]) + ";" + datos[2]

    #E:nivel
    #S:retorna los datos de ese nivel, False si nadie lo ha superado
    #R:nivel debe ser un entero positivo
    def mejor_marca(self, nivel):
        if not isinstance(nivel, int) or nivel <= 0:
            return False
        for datos in self.registros:
            if datos[0] == nivel:
                return datos
        return False

    #E:nivel, movimientos, nombre
    #S:True si es récord nuevo y se guarda, False si no
    #R:las tres entradas deben cumplir lo indicado
    def registrar(self, nivel, movimientos, nombre):
        if not isinstance(nivel, int) or nivel <= 0:
            return False
        if not isinstance(movimientos, int) or movimientos <= 0:
            return False
        if not self.es_nombre_valido(nombre):
            return False
        for datos in self.registros:
            if datos[0] == nivel:
                if movimientos < datos[1]: #si es empate no hay record
                    datos[1] = movimientos
                    datos[2] = nombre
                    self.guardar()
                    return True
                return False
        self.registros += [[nivel, movimientos, nombre]]
        self.guardar()
        return True

    #E:cantidad_niveles
    #S:lista con un registro por nivel, de 1 a cantidad_niveles, los niveles sin marca vienen como [nivel, 0, ""]
    #R:cantidad_niveles debe ser un entero positivo
    def tabla(self, cantidad_niveles):
        filas = []
        if not isinstance(cantidad_niveles, int) or cantidad_niveles <= 0:
            return filas
        for nivel in range(1, cantidad_niveles + 1):
            marca = self.mejor_marca(nivel)
            if isinstance(marca, list):
                filas += [marca]
            else:
                filas += [[nivel, 0, ""]]
        return filas