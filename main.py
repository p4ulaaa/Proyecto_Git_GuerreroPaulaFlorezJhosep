gastos = []
opcion = ""

while opcion != "4":
    print("==========================================")
    print(" MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS")
    print("==========================================")
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Ver total gastado")
    print("4. Salir")
    print("==========================================")
    opcion = input("Seleccione una opcion: ")
    

    if opcion == "1":
        descripcion = input("Descripcion: ")
        categoria = input("Categoria: ")
        valor = input("Valor: ")
        gastos.append([descripcion, categoria, int(valor)])
        print('Gasto "' + descripcion + '" registrado correctamente.')
    
    