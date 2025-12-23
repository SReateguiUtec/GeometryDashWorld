from colorama import init, Back
init(autoreset=True)

# World
world = [[5 for _ in range(156)] for _ in range(112)]

# Piso
listaP = [[3] * 120 for _ in range(39)]

# Cuadrado
listaC = [[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
          [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
          [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
          [2, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 2],
          [2, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 0, 0, 2],
          [2, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 0, 0, 2],
          [2, 0, 0, 2, 1, 1, 2, 2, 2, 2, 1, 1, 2, 0, 0, 2],
          [2, 0, 0, 2, 1, 1, 2, 0, 0, 2, 1, 1, 2, 0, 0, 2],
          [2, 0, 0, 2, 1, 1, 2, 0, 0, 2, 1, 1, 2, 0, 0, 2],
          [2, 0, 0, 2, 1, 1, 2, 2, 2, 2, 1, 1, 2, 0, 0, 2],
          [2, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 0, 0, 2],
          [2, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 0, 0, 2],
          [2, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 2],
          [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
          [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
          [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]]
# Postes
listaPosteSuperior = [[None, None, 4, 4, 4, None, None],
                     [None, 4, 4, 4, 4, 4, None],
                     [4, 4, 4, 4, 4, 4, 4],
                     [4, 4, 4, 4, 4, 4, 4],
                     [None, 4, 4, 4, 4, 4, None],
                     [None, None, 4, 4, 4, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, 2, 2, 2, None, None]]

listaPosteLateral = [[None, None, None, None, None, None, None, None, None, None, None, None, 4, 4, None, None],
                    [None, None, None, None, None, None, None, None, None, None, None, 4, 4, 4, 4, None],
                    [2, None, None, None, None, None, None, None, None, None, 4, 4, 4, 4, 4, 4],
                    [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, 4, 4, 4, 4],
                    [2, None, None, None, None, None, None, None, None, None, 4, 4, 4, 4, 4, 4],
                    [None, None, None, None, None, None, None, None, None, None, None, 4, 4, 4, 4, None],
                    [None, None, None, None, None, None, None, None, None, None, None, None, 4, 4, None, None]]

listaPosteInferior = [[None, None, 2, 2, 2, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, None, 2, None, None, None],
                     [None, None, 4, 4, 4, None, None],
                     [None, 4, 4, 4, 4, 4, None],
                     [4, 4, 4, 4, 4, 4, 4],
                     [4, 4, 4, 4, 4, 4, 4],
                     [None, None, 4, 4, 4, None, None]]

# Triangulos
listaT = [[None, None, None, None, None, None, None, 4, None, None, None, None, None, None, None],
          [None, None, None, None, None, None, None, 4, None, None, None, None, None, None, None],
          [None, None, None, None, None, None, 4, 2, 4, None, None, None, None, None, None],
          [None, None, None, None, None, None, 4, 2, 4, None, None, None, None, None, None],
          [None, None, None, None, None, 4, 2, 2, 2, 4, None, None, None, None, None],
          [None, None, None, None, None, 4, 2, 2, 2, 4, None, None, None, None, None],
          [None, None, None, None, 4, 2, 2, 2, 2, 2, 4, None, None, None, None, None],
          [None, None, None, None, 4, 2, 2, 2, 2, 2, 4, None, None, None, None, None],
          [None, None, None, 4, 2, 2, 2, 2, 2, 2, 2, 4, None, None, None],
          [None, None, None, 4, 2, 2, 2, 2, 2, 2, 2, 4, None, None, None],
          [None, None, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, None, None],
          [None, None, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, None, None],
          [None, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, None, None],
          [None, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, None, None],
          [4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4],
          [4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4]]

listaTlateral = [[4, 4, None, None, None, None, None, None, None, None, None, None, None, None, None, None],
                [2, 2, 4, 4, None, None, None, None, None, None, None, None, None, None, None, None],
                [2, 2, 2, 2, 4, 4, None, None, None, None, None, None, None, None, None, None],
                [2, 2, 2, 2, 2, 2, 4, 4, None, None, None, None, None, None, None, None],
                [2, 2, 2, 2, 2, 2, 2, 2, 4, 4, None, None, None, None, None, None],
                [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, None, None, None, None],
                [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, None, None],
                [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4],
                [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, None, None],
                [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, None, None, None, None],
                [2, 2, 2, 2, 2, 2, 2, 2, 4, 4, None, None, None, None, None, None],
                [2, 2, 2, 2, 2, 2, 4, 4, None, None, None, None, None, None, None, None],
                [2, 2, 4, 4, None, None, None, None, None, None, None, None, None, None, None, None],
                [4, 4, None, None, None, None, None, None, None, None, None, None, None, None, None, None]]

listaTinferior = [[4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4],
                 [4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4],
                 [None, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, None],
                 [None, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, None],
                 [None, None, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, None, None],
                 [None, None, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, None, None],
                 [None, None, None, 4, 2, 2, 2, 2, 2, 2, 2, 4, None, None, None],
                 [None, None, None, 4, 2, 2, 2, 2, 2, 2, 2, 4, None, None, None],
                 [None, None, None, None, 4, 2, 2, 2, 2, 2, 4, None, None, None, None],
                 [None, None, None, None, 4, 2, 2, 2, 2, 2, 4, None, None, None, None],
                 [None, None, None, None, None, 4, 2, 2, 2, 4, None, None, None, None, None],
                 [None, None, None, None, None, 4, 2, 2, 2, 4, None, None, None, None, None],
                 [None, None, None, None, None, None, 4, 2, 4, None, None, None, None, None, None],
                 [None, None, None, None, None, None, 4, 2, 4, None, None, None, None, None, None],
                 [None, None, None, None, None, None, None, 4, None, None, None, None, None, None, None],
                 [None, None, None, None, None, None, None, 4, None, None, None, None, None, None, None]]

def create_world():

    for i in range(39):
        for j in range(120):
            world[44 + i][0 + j] = listaP[i][j]

    for i in range(16):
        for j in range(16):
            world[28 + i][1 + j] = listaC[i][j]

    for i in range(len(listaPosteSuperior)):
        for j in range(len(listaPosteSuperior[i])):
            if listaPosteSuperior[i][j] is not None and 28 + i <= 44 and 23 + j < 30:
                world[28 + i][23 + j] = listaPosteSuperior[i][j]

    for i in range(len(listaPosteInferior)):
        for j in range(len(listaPosteInferior[i])):
            if listaPosteInferior[i][j] is not None and 83 + i <= 99 and 70 + j < 78:
                world[83 + i][55 + j] = listaPosteInferior[i][j]

    for i in range(len(listaPosteInferior)):
        for j in range(len(listaPosteInferior[i])):
            if listaPosteInferior[i][j] is not None and 83 + i <= 99 and 70 + j < 78:
                world[83 + i][1 + j] = listaPosteInferior[i][j]

    for i in range(len(listaPosteLateral)):
        for j in range(len(listaPosteLateral[i])):
            if listaPosteLateral[i][j] is not None and (48 + i < len(world)) and (120 + j < len(world[0])):
                world[48 + i][120 + j] = listaPosteLateral[i][j]

    for row in range(len(listaT)):
        for col in range(len(listaT[0])):
            if listaT[row][col] is not None:
                world[28 + row][33 + col] = listaT[row][col]

    for row in range(len(listaT)):
        for col in range(len(listaT[0])):
            if listaT[row][col] is not None:
                world[28 + row][98 + col] = listaT[row][col]

    for row in range(len(listaTlateral)):
        for col in range(len(listaTlateral[0])):
            if listaTlateral[row][col] is not None and (67 + row < len(world)) and (120 + col < len(world[0])):
                world[69 + row][120 + col] = listaTlateral[row][col]

    for row in range(len(listaTinferior)):
        for col in range(len(listaTinferior[0])):
            if listaTinferior[row][col] is not None:
                world[83 + row][30 + col] = listaTinferior[row][col]

    for row in range(len(listaTinferior)):
        for col in range(len(listaTinferior[0])):
            if listaTinferior[row][col] is not None:
                world[83 + row][69 + col] = listaTinferior[row][col]

    return world

def draw_world(world, coordenadas, move_count):

    d = {1: Back.BLUE, 0: Back.GREEN, 2: Back.BLACK, 3: Back.LIGHTBLACK_EX, 4: Back.YELLOW, 5: Back.LIGHTWHITE_EX, None: ''}

    #Definiendo el primer POV
    x_start, x_end = None, None
    y_start, y_end = None, None

    #Coordenadas base
    x1, y1 = coordenadas[0]
    x2, y2 = coordenadas[1]

    if move_count < 2:
        #POV Inicio
        x_start, x_end = x1, x2
        y_start, y_end = y1, y2

        # Imprimiendo el POV correspondiente
        for fila in range(y_start, y_end):
            for columna in range(x_start, x_end):
                if world[fila][columna] is None:
                    print('  ', end="")
                else:
                    print(d[world[fila][columna]] + '  ', end="")
            print()

    elif 2 <= move_count < 4:
        #POV 2
        x_start, x_end = x1 + 50, x2 + 78
        y_start, y_end = y1, y2

        # Imprimiendo el POV correspondiente
        for fila in range(y_start, y_end):
            for columna in range(x_start, x_end):
                if world[fila][columna] is None:
                    print('  ', end="")
                else:
                    print(d[world[fila][columna]] + '  ', end="")
            print()

    elif 4 == move_count:
        # POV 3
        x_start, x_end = x1 + 78, x2 + 78
        y_start, y_end = y1 + 35, y2 + 30

        # Imprimiendo el POV correspondiente
        for fila in range(y_start, y_end):
            for columna in range(x_start, x_end):
                if world[fila][columna] is None:
                    print('  ', end="")
                else:
                    print(d[world[fila][columna]] + '  ', end="")
            print()

    elif 5 <= move_count < 8:
        # POV 4
        x_start, x_end = x1 + 50, x2 + 78
        y_start, y_end = y1 - 60, y2 - 60

        # Imprimiendo el POV correspondiente
        for fila in range(y_start, y_end):
            for columna in range(x_start, x_end):
                if world[fila][columna] is None:
                    print('  ', end="")
                else:
                    print(d[world[fila][columna]] + '  ', end="")
            print()

    elif move_count >= 8:

        # POV Final
        x_start, x_end = x1, x2 - 10
        y_start, y_end = y1 - 60, y2 - 60

        # Imprimiendo el POV correspondiente
        for fila in range(y_start, y_end):
            for columna in range(x_start, x_end):
                if world[fila][columna] is None:
                    print('  ', end="")
                else:
                    print(d[world[fila][columna]] + '  ', end="")
            print()

def move_player(world, posicion_x, posicion_y, option, move_count):

    #Borra el cuadrado en la posicion previa
    for i in range(posicion_y, posicion_y + 16):
        for j in range(posicion_x, posicion_x + 16):
            if i < len(world) and j < len(world[0]):
                world[i][j] = 5

    # Redibujar los postes en sus posiciones
    for i in range(len(listaPosteSuperior)):
        for j in range(len(listaPosteSuperior[i])):
            if listaPosteSuperior[i][j] is not None and 28 + i <= 44 and 23 + j < 30:
                world[28 + i][23 + j] = listaPosteSuperior[i][j]

    for i in range(len(listaPosteInferior)):
        for j in range(len(listaPosteInferior[i])):
            if listaPosteInferior[i][j] is not None and 83 + i <= 99 and 70 + j < 78:
                world[83 + i][55 + j] = listaPosteInferior[i][j]

    for i in range(len(listaPosteInferior)):
        for j in range(len(listaPosteInferior[i])):
            if listaPosteInferior[i][j] is not None and 83 + i <= 99 and 70 + j < 78:
                world[83 + i][1 + j] = listaPosteInferior[i][j]

    for i in range(len(listaPosteLateral)):
        for j in range(len(listaPosteLateral[i])):
            if listaPosteLateral[i][j] is not None and (55 + i < len(world)) and (120 + j < len(world[0])):
                world[48 + i][120 + j] = listaPosteLateral[i][j]

    print(f"Before movement - posicion_x: {posicion_x}, posicion_y: {posicion_y}")

    if option == "right":
        posicion_x += 16
    elif option == "up":
        posicion_y -= 16
        posicion_x += 32
        posicion_y += 16

    print(f"After movement - posicion_x: {posicion_x}, posicion_y: {posicion_y}")

    # Verifica la condición de transporte
    if posicion_x >= 98 and posicion_y <= 44:
        posicion_x = 120
        posicion_y = 48
    elif posicion_x == 152 and posicion_y <= 48:
        posicion_x = 103
        posicion_y = 83
    elif posicion_x > 120 and posicion_y == 48:
        posicion_x = 120
        posicion_y = 69
    elif posicion_x > 103: #Primer right inferior
        posicion_x = 87
        posicion_y = 83

    if 7 <= move_count < 8 and posicion_y >= 83 and posicion_x <= 119: #Entre los 2 triangulos
        posicion_x = 48
        posicion_y = 83
    if 8 <= move_count < 9 and posicion_y == 83 and posicion_x == 80: #Salida del triangulo
        posicion_x = 13
        posicion_y = 83
    if move_count >= 9 and posicion_x >= 29:
        posicion_x = 1
        posicion_y = 83
    if move_count >= 9 and posicion_y >= 83 and posicion_x >= 45:
        posicion_x = 1
        posicion_y = 83

    #Posición actual del cuadrado
    for i in range(16):
        for j in range(16):
            if posicion_y + i < len(world) and posicion_x + j < len(world[0]):
                world[posicion_y + i][posicion_x + j] = listaC[i][j]
    return posicion_x, posicion_y

def game_over(posicion_x, posicion_y, option, coordenadas):

    new_y = 0
    new_x = 0
    #Calculamos la nueva posicion del cuadrado cercana al triangulo
    if option == 'right':
        new_x = posicion_x
        new_y = posicion_y
    elif option == 'up':
        new_x = posicion_x
        new_y = posicion_y

    # Verificar si la nueva posición está dentro del triángulo
    while True:
        if (new_y + 16 > 28 and new_y < 44) and (new_x + 16 > 33 and new_x < 48):
            world = create_world()
            draw_world_game_over(world, coordenadas)
            return True
        elif (new_y + 16 > 28 and new_y < 44) and (new_x + 16 > 98 and new_x < 113):
            world = create_world()
            draw_world_game_over(world, coordenadas)
            return True
        elif (new_y + 16 > 69 and new_y < 83) and (new_x + 16 > 120 and new_x < 136):
            world = create_world()
            draw_world_game_over(world, coordenadas)
            return True
        elif (new_y + 16 > 83 and new_y < 96) and (new_x + 16 > 30 and new_x < 45):
            world = create_world()
            draw_world_game_over(world, coordenadas)
            return True
        elif (new_y + 16 > 83 and new_y < 96) and (new_x + 16 > 69 and new_x < 84):
            world = create_world()
            draw_world_game_over(world, coordenadas)
            return True
        return False
        
def draw_world_game_over(world, coordenadas):

    d = {1: Back.BLUE, 0: Back.GREEN, 2: Back.BLACK, 3: Back.LIGHTBLACK_EX, 4: Back.YELLOW, 5: Back.LIGHTWHITE_EX,
         None: ''}

    x1 = coordenadas[0][0]
    y1 = coordenadas[0][1]
    x2 = coordenadas[1][0]
    y2 = coordenadas[1][1]

    for fila in range(y1, y2):
        for columna in range(x1, x2):
            if world[fila][columna] is None:
                print('  ', end="")
            else:
                print(d[world[fila][columna]] + '  ', end="")
        print()

def winner(posicion_x, posicion_y, coordenadas, world):

    d = {1: Back.BLUE, 0: Back.GREEN, 2: Back.BLACK, 3: Back.LIGHTBLACK_EX, 4: Back.YELLOW, 5: Back.LIGHTWHITE_EX,
         None: ''}

    target_x = 1
    target_y = 83

    posicion_finalx = 1
    posicion_finaly = 28

    x1 = coordenadas[0][0]
    y1 = coordenadas[0][1]
    x2 = coordenadas[1][0]
    y2 = coordenadas[1][1]

    if posicion_x == target_x and posicion_y == target_y:
        # Dibujamos el cuadrado
        for i in range(16):
            for j in range(16):
                world[posicion_finaly + i][posicion_finalx + j] = listaC[i][j]
        # Dibujamos el POV Incial
        for fila in range(y1, y2):
            for columna in range(x1, x2):
                if world[fila][columna] is None:
                    print('  ', end="")
                else:
                    print(d[world[fila][columna]] + '  ', end="")
            print()

        return True
    return False