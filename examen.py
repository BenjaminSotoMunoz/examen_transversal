recorridos = {
    # ORIGEN | DESTINO | DISTANCIA KM | TIPO BUS | SERVICIO | WIFI  
    'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'día', True],
    'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
    'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'día', False],
    'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'día', True],
    'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
    'R006': ['Santiago', 'Rancagua', 90, 'normal', 'día', True],

}
ventas = {
    # PRECIO | ASIENTOS
    'R001': [7990, 20],
    'R002': [25990, 0],
    'R003': [1990, 35],
    'R004': [12990, 8],
    'R005': [18990, 3],
    'R006': [4990, 12],

}


def leer_opcion():
    print("""
========== MENÚ PRINCIPAL ==========
1. Asientos por ciudad de origen
2. Búsqueda de recorridos por rango de precio
3. Actualizar precio de recorrido
4. Agregar recorrido
5. Eliminar recorrido
6. Salir
=====================================
""")
    
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))

            if opcion == 1:
                asientos_origen("santiago", recorrido=recorridos, ventas=ventas)
            elif opcion == 2:
                while True:
                    try:
                        p_min = int(input("Ingrese el precio minimo: "))

                        if p_min < 0:
                            print("ERROR: El valor no puede ser negativo")
                            continue

                        p_max = int(input("Ingrese el precio maximo: "))

                        if p_max < 0:
                            print("ERROR: El valor no puede ser negativo")
                            continue

                        if p_min > p_max:
                            print("ERROR: El precio minimo no debe ser mayor al maximo")
                            continue

                        busqueda_precio(p_min=p_min, p_max=p_max, venta=ventas, recorridos=recorridos)
                        break
                    except ValueError:
                        print("ERROR: La opcion ingresada debe ser un número")
            elif opcion == 3:
                while True:
                    try:
                        codigo = input("Ingrese el codigo: ")
                        nuevoPrecio = int(input("Ingrese el nuevo precio: "))

                        if nuevoPrecio < 0:
                            print("ERROR: El valor no puede ser negativo")
                            continue
                        
                        actualizar = actualizar_precio(codigo, nuevoPrecio, ventas=ventas)

                        if actualizar == True:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")

                        continuar = input("¿Desea actualizar otro precio (s/n)? ")

                        if continuar.lower() == "s":
                            continue
                        else:
                            break 
                    except ValueError:
                        print("ERROR: La opcion ingresada debe ser un número")
                
            elif opcion == 4:
                while True:
                    codigo = input("Ingrese código del recorrido: ")
                    if validar_espacios(codigo) == False:
                        print("Error al ingresar el codigo")
                        continue

                    origen = input("Ingrese origen: ")
                    if validar_espacios(origen) == False:
                        print("Error al ingresar el origen")
                        continue

                    destino = input("Ingrese destino: ")
                    if validar_espacios(destino) == False:
                        print("Error al ingresar el destino")
                        continue

                    distancia = input("Ingrese distancia (km): ")
                    if validar_distancia(distancia) == False:
                        print("Error al ingresar la distancia")
                        continue

                    tipo_bus = input("Ingrese tipo de bus (normal/semi-cama/cama): ")
                    if validar_tipo_bus(tipo_bus):
                        print("Error al ingresar el tipo de bus, confirme que el tipo sea aceptado")
                        continue

                    servicio = input("Ingrese el servicio")
                    if servicio.lower() != "dia" and  servicio.lower() != "noche":
                        print("Error al ingresar el servicio")
                        continue

                    wifi = input("¿Tiene WiFi? (s/n): ")
                    if wifi.lower() != "s" and wifi.lower != "n":
                        print("Error al ingresar WiFi")
                        continue

                    precio = input("Ingrese precio: ")
                    if validar_distancia(precio) == False:
                        print("Error al ingresar el precio")
                        continue
                    
                    ingreseAsientos = input("Ingrese asientos: ")
                    if validar_distancia(ingreseAsientos) == False:
                        print("Error al ingresar los asientos")
                        continue

                    agregado = agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, wifi, precio, ingreseAsientos)

                    if agregado == True:
                        print("Recorrido agregado")
                    else:
                        print("El código ya existe")

            elif opcion == 5:
                while True:
                    codigo = input("Ingrese codigo del recorrido a eliminar: ")
                    if validar_espacios(codigo) == False:
                        print("ERROR: El codigo no debe tener espacios")
                        continue

                    eliminado = eliminar_recorrido(codigo, ventas, recorridos)

                    if eliminado == False:
                        print("Recorrido eliminado")
                    else:
                        print("El código no existe")

                    break
            elif opcion == 6:
                print("Programa finalizado.")
                break
        except ValueError:
            print("ERROR: La opcion ingresada debe ser un número")


def asientos_origen(origen, recorrido, ventas):
    # print(f"{recorrido.items()}")
    totalAsientos = 0

    for r in recorrido.items():
        if r[1][0].lower() == origen.lower():
            for v in ventas.items():
                if v[0] == r[0]:
                    totalAsientos = totalAsientos + v[1][1]
                    # print(f"{v[1][1]}")

    print(f"El total de asientos disponible es de: {totalAsientos}")

def busqueda_precio(p_min, p_max, venta, recorridos):
    recorridosEncontrados = []
    for v in venta.items():
        if v[1][0] >= p_min and v[1][0] <= p_max and v[1][1] != 0:
            recorridosEncontrados.append(f"{recorridos[v[0]][0]}-{recorridos[v[0]][1]}--{v[0]}")
    recorridosEncontrados.sort()
    print(recorridosEncontrados)


def buscar_codigo(codigo, ventas):
    for v in ventas.items():
        if v[0].lower() == codigo.lower():
            return True
        
    return False

def actualizar_precio(codigo, nuevo_precio, ventas):
    codigoExiste = buscar_codigo(codigo, ventas)

    if codigoExiste == False:
        return False
    
    ventas[codigo.upper()][0] = nuevo_precio
    return True

def validar_Codigo(codigo, ventas, recorridos):
    if validar_espacios(codigo) == False:
        return False
    
    for v in ventas.items():
        if codigo.lower() == v[0]:
            return False
        
    for r in recorridos.items():
        if codigo.lower() == r[0]:
            return False
    
    return True

def validar_espacios(valor):
    if valor == '' or valor != valor.replace(" ", ""):
        return False
    
    return True
    
def validar_distancia(distancia):
    try:
        distancia = int(distancia)

        if distancia < 0:
            return False
        
        return True

    except ValueError:
        return False

def validar_tipo_bus(tipo_bus):
    if tipo_bus != 'normal' and tipo_bus != 'semi-cama' and tipo_bus != 'cama':
        return False
    
    return True

def agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, tiene_wifi, precio, asientos, ventas, recorridos):
    if validar_Codigo(codigo) == False:
        return False
    
    recorridos[codigo.upper()] = [origen, destino, distancia, tipo_bus, servicio, tiene_wifi]
    ventas[codigo.upper()] = [precio, asientos]

    return True

def eliminar_recorrido(codigo, ventas, recorridos):
    encontrado = buscar_codigo(codigo, ventas)
    if encontrado == True:
        recorridos.pop(codigo.upper())
        ventas.pop(codigo.upper())
        return True
    else:
        return False

leer_opcion()