from datos import (
    crear_almacen_memoria,
    guardar_costos_fijos,
    guardar_producto,
    guardar_simulacion_historial,
)
from logica import (
    calcular_simulacion,
    calcular_utilidad,
    validar_monto_no_negativo,
    validar_parametros_producto,
    validar_rango_opcion,
)
from presentacion import (
    leer_numero_float,
    leer_numero_int,
    mostrar_mensaje,
    mostrar_menu,
    mostrar_reporte_simulacion,
    mostrar_reporte_utilidad,
)


def ejecutar():
    """Ejecuta el bucle principal del simulador."""
    almacen = crear_almacen_memoria()
    opcion = 0

    while opcion != 4:
        opcion = mostrar_menu()

        if not validar_rango_opcion(opcion):
            mostrar_mensaje("Opción no válida. Intente del 1 al 4.")
            continue

        if opcion == 1:
            costos_tmp = leer_numero_float("Ingrese el total de costos fijos mensuales ($): ")
            if costos_tmp is None or not validar_monto_no_negativo(costos_tmp):
                mostrar_mensaje("El costo fijo debe ser un número mayor o igual a 0.")
            else:
                guardar_costos_fijos(almacen, costos_tmp)
                mostrar_mensaje(f"Costos fijos registrados: ${almacen['costos_fijos']:.2f}")

        elif opcion == 2:
            producto = input("Nombre del producto: ").strip()
            costo_var = leer_numero_float("Costo variable por unidad ($): ")
            margen = leer_numero_float("Margen de ganancia deseado (% ej. 30): ")

            if (
                not producto
                or costo_var is None
                or margen is None
                or not validar_parametros_producto(costo_var, margen)
            ):
                mostrar_mensaje("Datos inválidos. Revise el nombre, costo >= 0 y margen entre 1 y 99.")
            else:
                simulacion = calcular_simulacion(
                    producto, costo_var, margen, almacen["costos_fijos"]
                )
                guardar_producto(almacen, simulacion)
                mostrar_reporte_simulacion(simulacion)

        elif opcion == 3:
            if almacen["ultimo_producto"] is None:
                mostrar_mensaje("Primero simule un producto (opción 2).")
            else:
                unidades_est = leer_numero_int("¿Cuántas unidades estima vender al mes? ")
                if unidades_est is None or not validar_monto_no_negativo(unidades_est):
                    mostrar_mensaje("Las unidades estimadas deben ser un entero mayor o igual a 0.")
                else:
                    proyeccion = calcular_utilidad(
                        almacen["ultimo_producto"], unidades_est, almacen["costos_fijos"]
                    )
                    guardar_simulacion_historial(almacen, proyeccion)
                    mostrar_reporte_utilidad(proyeccion)

    mostrar_mensaje("Programa finalizado. Hasta pronto.")


if __name__ == "__main__":
    ejecutar()