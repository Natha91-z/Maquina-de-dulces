print('*** sistema de venta de dulces ***')

# Lista de dulces
dulces = [
    {'id': 1, 'nombre': 'Chicle', 'precio': 5},
    {'id': 2, 'nombre': 'Caramelo', 'precio': 15},
    {'id': 3, 'nombre': 'Chocolate', 'precio': 25},
]

# Productos que ya se vendieron
productos = []

def mostrar_dulces():
    pass

def comprar_dulce():
    pass

def mostrar_ticket():
    pass

# Programa principal
if __name__ == '__main__':
    # Menu principal
    while True:
        print('\n1. Mostrar dulces')
        print('2. Comprar dulce')
        print('3. Mostrar ticket')
        print('4. Salir')

        opcion = input('Seleccione una opción: ')

        if opcion == '1':
            mostrar_dulces()
        elif opcion == '2':
            comprar_dulce()
        elif opcion == '3':
            mostrar_ticket()
        elif opcion == '4':
            print('Gracias por su compra. ¡Hasta luego!')
            break
        else:
            print('Opción no válida. Por favor, intente de nuevo.')