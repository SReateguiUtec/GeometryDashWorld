from geometry_dashworld2 import create_world, draw_world, move_player, game_over, winner

def main():

    print("Ingrese 'init' para dibujar el mundo.")
    command = input("Comando: ")
    posicion_x = 1
    posicion_y = 28
    move_count = 0

    while True:
        if command.strip().lower() == 'init':
            world = create_world()
            coordenadas = [
                (0, 0),  # (x1, y1)
                (78, 56),  # (x2, y2)
                (0, 83)  # Winner
            ]
            draw_world(world, coordenadas,move_count)
            break
        else:
            command = input("Ingrese el input indicado: ")

    while True:
        option = input("Ingrese la dirección de movimiento (right o up): ").strip().lower()
        if option in ['right', 'up']:
            posicion_x, posicion_y = move_player(world, posicion_x, posicion_y, option, move_count)
            draw_world(world, coordenadas,move_count)

            # Incrementa y maneja move_count
            move_count += 1
            print("Contador de movimiento --> ", move_count)
            if move_count > 10:
                move_count = 0
            if game_over(posicion_x, posicion_y, option, coordenadas):
                print("GAME OVER.")
                break
            if winner(posicion_x, posicion_y, coordenadas, world):
                print("WINNER, felicidades!")
                break
        else:
            print("Opción de movimiento no válida.")


if __name__ == "__main__":
    main()
