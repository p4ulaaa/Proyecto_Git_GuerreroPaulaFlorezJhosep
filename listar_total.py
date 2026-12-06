def listar_gastos(gastos):
    if len(gastos) == 0:
        print("\nNo hay gastos registrados.")

    else:
        print("\n========== LISTA DE GASTOS ==========")

        for gasto in gastos:
            print("-----------------------------------")
            print("Descripción:", gasto[0])
            print("Categoría:", gasto[1])
            print("Valor: $", gasto[2])

        print("===================================")

def mostrar_total(gastos):

    total = 0

    for gasto in gastos:
        total = total + gasto["valor"]

    print("\n========== TOTAL GASTADO ==========")
    print("Gastos registrados:", len(gastos))
    print("Total gastado: $", total)
    print("==================================")