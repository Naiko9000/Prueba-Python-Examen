def imprimir_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Unidades por tipo de arreglo
2. Búsqueda de arreglos por rango de precio
3. Actualizar precio de arreglo
4. Agregar arreglo
5. Eliminar arreglo
6. Salir
=====================================""")
    
def opcion_menu():
    while True:
        imprimir_menu()
        try:
            opcion_elegir = int(input("Favor ingresar una opcion valida del menu: "))
            if opcion_elegir >= 1 and opcion_elegir <= 6:
                print("Opcion valida")
                return opcion_elegir
            
            else:
                print("Favor ingresar una opcion valida")
        except ValueError:
            print("Favor ingresar texto numerico")

arreglos = {
'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True, 'primavera'],
'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todo año'],
'FLO3': ['Ramo Solar', 'ramo', 'amarillo', 'S', False, 'verano'],
'FLO4': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'todo año'],
'FLO5': ['Ramo Bosque', 'ramo', 'verde', 'L', False, 'otoño'],
'FLO6': ['Caja Noche', 'caja', 'morado', 'M', True, 'invierno'],
}


bodega = {
'FLO1': [15990, 8],
'FLO2': [29990, 3],
'FLO3': [9990, 12],
'FLO4': [24990, 5],
'FLO5': [19990, 0],
'FLO6': [22990, 6],
}

while True:
    opcion_validada = opcion_menu()

    if opcion_validada == 1:
        print("Hola")

    elif opcion_validada == 2:
        print("Adios")