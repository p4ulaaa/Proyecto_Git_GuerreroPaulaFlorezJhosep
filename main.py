from listar_total import listar_gastos, mostrar_total
gastos = []
opcion = ""

while opcion != "4":
    print("==========================================")
<<<<<<< HEAD
    print(" MIBOLSILLO - CONTROL DE GASTOS")
=======
    print(" MIBOLSILLO - JHOSEP ver.")
>>>>>>> 5f05dd0da02725a56611cdb6982efb919d4711d4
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

        valido = False
        while valido == False:
            valor = input("Valor: ")
        try:
            numero = int(valor)
            if numero > 0:
                valido = True
            else:
                print("El valor debe ser mayor que cero.")
        except ValueError:
            print("Escribe solo numeros.")
            
        gastos.append([descripcion, categoria, int(valor)])
        print('Gasto "' + descripcion + '" registrado correctamente.')

    elif opcion == "2":
        listar_gastos(gastos)

    elif opcion == "3":
        mostrar_total(gastos)
    
    