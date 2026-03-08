import random

#Define un tablero de 5x5 y un máximo de 20 turnos
ROWS = 5
COLS = 5
TURNOS_MAX = 20
#Movimientos posibles: derecha, izquierda, abajo, arriba
MOVIMIENTOS = [(0,1), (0,-1), (1,0), (-1,0)]

# Crea un tablero vacío
def crear_tablero(rows, cols):
    return [["." for _ in range(cols)] for _ in range(rows)] # el ¨_¨ es una convención para indicar que no se usará esa variable, en este caso el índice de la columna.

# Colocar personajes
def colocar_personajes(tablero, raton, gato, obstaculos=[]):
    for o in obstaculos:
        tablero[o[0]][o[1]] = "#"
    tablero[raton[0]][raton[1]] = "R"
    tablero[gato[0]][gato[1]] = "G"

# Mostrar tablero 
def mostrar_tablero(tablero):
    for fila in tablero:
        print(" ".join(fila))
    print()

# Distancia Manhattan dif abs rows + dif abs cols siempre es positiva 
def distancia(pos1, pos2):
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

# Genera movimientos válidos considerando los límites del tablero y obstáculos
def movimientos_validos(pos, rows, cols, obstaculos=[]):
    opciones = []
    for mov in MOVIMIENTOS:
        nueva_fila = pos[0] + mov[0]
        nueva_col = pos[1] + mov[1]
        if 0 <= nueva_fila < rows and 0 <= nueva_col < cols:
            if (nueva_fila, nueva_col) not in obstaculos:
                opciones.append((nueva_fila, nueva_col))
    return opciones

# Ratón usa greedy (huye)
def mover_raton_inteligente(raton, gato, rows, cols, obstaculos=[]):
    opciones = movimientos_validos(raton, rows, cols, obstaculos)
    if not opciones:
        return raton
    mejor_distancia = -1 #valor centinela 
    mejores = []
    for op in opciones:
        d = distancia(op, gato)
        if d > mejor_distancia:
            mejor_distancia = d
            mejores = [op]
        elif d == mejor_distancia:
            mejores.append(op)
    return random.choice(mejores)

# Gato usa greedy (persigue)
def mover_gato_inteligente(gato, raton, rows, cols, obstaculos=[]):
    opciones = movimientos_validos(gato, rows, cols, obstaculos)
    if not opciones:
        return gato
    mejor_distancia = float("inf")
    mejores = []
    for op in opciones:
        d = distancia(op, raton)
        if d < mejor_distancia:
            mejor_distancia = d
            mejores = [op]
        elif d == mejor_distancia:
            mejores.append(op)
    return random.choice(mejores)

# Evaluación de estado para Minimax
def evaluar_estado(raton, gato, turno):
    if raton == gato:
        return -100  # gato gana
    if turno >= TURNOS_MAX:
        return 100   # ratón escapa
    return distancia(raton, gato)

# Minimax
def minimax(raton, gato, turno, profundidad, maximizando, obstaculos):
    # casos base: si se alcanza la profundidad máxima, el gato atrapa al ratón o se agotan los turnos
    if profundidad == 0 or raton == gato or turno >= TURNOS_MAX:
        return evaluar_estado(raton, gato, turno), raton if maximizando else gato
# divide en dos ramas: true raton false gato
    if maximizando:  # turno del ratón
        mejor_valor = -999 # valor centinela
        mejor_mov = raton
        for op in movimientos_validos(raton, ROWS, COLS, obstaculos):
            valor, _ = minimax(op, gato, turno, profundidad-1, False, obstaculos)#recursividad
            if valor > mejor_valor:
                mejor_valor = valor
                mejor_mov = op
        return mejor_valor, mejor_mov
    else:  # turno del gato
        mejor_valor = 999
        mejor_mov = gato
        for op in movimientos_validos(gato, ROWS, COLS, obstaculos):
            valor, _ = minimax(raton, op, turno+1, profundidad-1, True, obstaculos)#turno+1 porque el gato termina el turno completo
            if valor < mejor_valor:
                mejor_valor = valor
                mejor_mov = op
        return mejor_valor, mejor_mov
# Juego principal
def juego(personaje="raton", dificultad=2, obstaculos=[(2,2),(1,3)]):
    tablero = crear_tablero(ROWS, COLS)
    raton = (0,0)
    gato = (4,4)
    colocar_personajes(tablero, raton, gato, obstaculos)
    mostrar_tablero(tablero)

    for turno in range(TURNOS_MAX):
        tablero = crear_tablero(ROWS, COLS)

        # Turno del ratón
        if personaje == "raton":
            _, raton = minimax(raton, gato, turno, dificultad, True, obstaculos)
        else:
            raton = mover_raton_inteligente(raton, gato, ROWS, COLS, obstaculos)

        # Turno del gato
        if personaje == "gato":
            _, gato = minimax(raton, gato, turno, dificultad, False, obstaculos)
        else:
            gato = mover_gato_inteligente(gato, raton, ROWS, COLS, obstaculos)

        colocar_personajes(tablero, raton, gato, obstaculos)
        print(f"Turno {turno+1}:")
        mostrar_tablero(tablero)

        if raton == gato:
            print("¡El gato atrapó al ratón!")
            return
    print("¡El ratón escapó!")

if __name__ == "__main__":
    personaje = input("¿Quieres jugar como raton o gato? ")
    dificultad = int(input("Dificultad (1-6): "))
    juego(personaje=personaje, dificultad=dificultad, obstaculos=[(2,2),(1,3)])