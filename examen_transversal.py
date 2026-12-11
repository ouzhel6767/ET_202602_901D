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
acumulador_total=0

def validar_tipo(tipo):
    return len(tipo.strip()) >0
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

def cupos_tipo(paquetes, oferta, tipo):
    tipo = input("Ingrese el tipo de paquete: ").lower()
    for i in paquetes:
        if tipo == paquetes[1]:
            print("Codigo:",oferta[i],"--->","Cupos disponibles:",oferta[1])
            acumulador_total +=oferta[1]

def busqueda_precio(paquetes, oferta, p_min,p_max):
    while True:
        try:
            p_min = int(input("Ingrese el precio mínimo para buscar: "))
            if p_min >= 0 and p_min >= p_max:
                break
            else:
                continue
        except ValueError:
            print("Debe ingresar valores enteros")
    while True:
        try:
            p_max = int(input("Ingrese el precio máximo para buscar: "))
            if p_max >= p_min:
                break
            else:
                print("Elprecio mínimo debe ser mayor o igual a cero y menor o igual precio máximo")
                continue
        except ValueError:
            print("Debe ingresar valores enteros")
    encontrado = False
    for i in oferta:
        if (p_min <= oferta[0] and p_max >= oferta[0]) and(oferta[1] !=0):
            print("Nombre:",paquetes[0],"|","Codigo:", paquetes[i])
            encontrado=True
    else:
        print("No hay paquetes en ese rango de precio.")
        encontrado

def actualizar_precio(oferta, codigo, nuevo_precio):
    codigo = input("Ingrese el codigo del producto a buscar: ").upper()
    while True:
        try:
            nuevo_precio = int(input("Ingrese el nuevo precio: "))
            if nuevo_precio >0:
                break
            else:
                continue
        except ValueError:
            print("Ingrese un número entero")
    while True:
        for i in oferta:
            if codigo == i in oferta:
                
                oferta[1] = nuevo_precio
                print("Precio actualizado")
                return True
            else:
                print("El codigo no existe.")
                return False
            
        pregunta = input("¿Desea actualizar otro precio?(s/n): ").lower()
        if pregunta == "s":
            continue
        else:
            break

def agregar_paquete(oferta, paquetes):
    codigo = input("Ingrese el codigo: ")
    nombre = input("Ingrese el nombre:")
    tipo = input("Ingrese el tipo:")
    precio=int(input("Ingrese el precio: "))
    cupos=int(input("Ingrese los cupos: "))
    paquetes.append({
        codigo: [nombre, tipo,] 
    })
    oferta.append({
        codigo:[precio, cupos]
    })


def buscar_codigo(diccionario,codigo):




def eliminar_paquete(paquetes,oferta,codigo):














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
            cupos_tipo(paquetes, oferta, tipo)
        if opcion == 2:
            busqueda_precio(paquetes, oferta, p_min,p_max)
        if opcion == 3:
            actualizar_precio(oferta, codigo, nuevo_precio)
        if opcion == 4:
            agregar_paquete(oferta, paquetes)
        if opcion == 5:
            print("5")
        if opcion == 6:
            print("Programa finalizado")
            break

menu_ejecutar()




