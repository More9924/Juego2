import random

# Lista de opciones
lista = ['Piedra', 'Papel', 'Tijera']

print("Bienvenido al juego de Piedra, Papel o Tijera!")
print("1: Piedra 2: Papel 3: Tijera 4: Salir")

while True:
    # Selección aleatoria de la PC dentro del bucle
    pc = random.choice(lista)
    
    try:
        # Solicitar entrada del usuario
        valor = int(input('Elige una opción: '))
        
        # Determinar la elección del jugador basada en el valor introducido
        if valor == 1:
            jugador = 'Piedra'
        elif valor == 2:
            jugador = 'Papel'
        elif valor == 3:
            jugador = 'Tijera'
        elif valor == 4:
            print("Cerrando el juego. ¡Hasta luego!")
            break
        else:
            print('Valor numérico inválido. Debes ingresar 1, 2, 3 o 4.')
            continue  # Vuelve a solicitar la entrada
        
        # Mostrar la elección del jugador y de la PC
        print(f"Elegiste: {jugador}")
        print(f"La PC eligió: {pc}")

        # Determinar el resultado
        if jugador == pc:
            print("Empate")
        elif (jugador == 'Piedra' and pc == 'Tijera') or \
             (jugador == 'Papel' and pc == 'Piedra') or \
             (jugador == 'Tijera' and pc == 'Papel'):
            print("Ganaste")
        else:
            print("Perdiste")

        print("")  # Espacio en blanco para mejorar la legibilidad

    except ValueError:
        # Manejar el caso donde la entrada no puede convertirse a entero
        print('Entrada inválida. Por favor, ingresa un número.')

print("Adiós!!")