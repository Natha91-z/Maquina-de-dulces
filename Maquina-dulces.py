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
    print('\nDulces disponibles:')
    for dulce in dulces:
        print(f"{dulce.get('id')}. {dulce.get('nombre')} - ${dulce.get('precio')}0")
        
        
def mostrar_dulces_por_id(id_dulce):
    for dulce in dulces:
        if dulce['id'] == id_dulce:
            return dulce
    # no se encuentra el dulce
    return None

def comprar_dulce():
    id_dulce = int(input('Ingrese el ID del dulce que desea comprar: '))
    dulce = mostrar_dulces_por_id(id_dulce)

    if dulce:
        productos.append(dulce)
        print(f'Has comprado: {dulce["nombre"]} por ${dulce["precio"]}')
    else:
        print('Dulce no encontrado. Por favor, intente de nuevo.')
        
        
        
def mostrar_ticket():
    print('\nTicket de compra:')
    total = 0
    for producto in productos:
        print(f"{producto.get('nombre')} - ${producto.get('precio')}")
        total += producto.get('precio')
    print(f'Total a pagar: ${total}')
    
    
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