paquetes={
    'TW001':['Caribe Express', 'relax', 7, True, False, 'Santiago'],
    'TW002':['Aventura Patagonia', 'aventura', 10, False, True, 'Puerto Montt'],
    'TW003':['Europa Cultural', 'cultural', 15, True, True,'Santiago'],
    'TW004':['Altiplano Trek', 'aventura', 8,False,True,'Arica'],
    'TW005':['Playa Relax', 'relax',5,True,False, 'La serena'],
    'TW006':['Santiago Histórico', 'cultural',3,False,True,'Santiago']
}

oferta ={
    'TW001':[850000,20],
    'TW002':[620000,12],
    'TW003':[2990000,0],
    'TW004':[480000,8],
    'TW005':[390000,15],
    'TW006':[180000,25]
}

def validar_precio(precio):
    return precio >0
def validar_cupos(cupos):
    return cupos >=0
def validar_nombre(nombre):
    return len(nombre.strip()) >0
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese la opcion a ejecutar: "))
            if opcion <1 or opcion >6:
                print("Ingrese una opcion entre 1 y 6")
                menu()
                continue
            else:
                return opcion
        except ValueError:
            print("Debe seleccionar una opción válida")
            menu()
def validar_dias(dias):
    return dias >0
def validar_ciudad(ciudad_base):
    return len(ciudad_base.strip()) >0

















def menu():
    print("==============================")
    print("1. Cupos por tipo de paquete")
    print("2. Búsqueda de paquetes por rango de precio")
    print("3. Actualizar precio de paquete")
    print("4. Agregar paquete")
    print("5. Eliminar paquete")
    print("6. Salir")
    print("==============================")

def menu_ejecutar():
    while True:
        menu()
        opcion = leer_opcion()
        if opcion == 1:
            print("1")
        if opcion == 2:
            print("2")
        if opcion == 3:
            print("3")
        if opcion == 4:
            print("4")
        if opcion == 5:
            print("5")
        if opcion == 6:
            print("Saliendo...")
            break

menu_ejecutar()