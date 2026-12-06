def listar_gastos(gastos):
    if len(gastos) == 0:
        print("\nNo hay gastos registrados.")
    else:
        print("\n========== LISTA DE GASTOS ==========")

        for gasto in gastos:
            print("-----------------------------------")
            print("Descripción:", gasto["descripcion"])
            print("Categoría:", gasto["categoria"])
            print("Valor: $", gasto["valor"])

        print("===================================")

def mostrar_total(gastos):

    total = 0

    for gasto in gastos:
        total = total + gasto["valor"]