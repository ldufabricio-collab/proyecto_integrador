def mostrar_menu():
    """Muestra el menú principal y solicita una opción al usuario."""
    print("\n--- SIMULADOR FINANCIERO (3 CAPAS) ---")
    print("1. Costos Fijos")
    print("2. Simular Producto")
    print("3. Proyectar Utilidad")
    print("4. Salir")
    entrada = input("Seleccione una opción (1-4): ").strip()

    try:
        return int(entrada)
    except ValueError:
        return -1


def leer_numero_float(mensaje):
    """Lee un número decimal desde consola; retorna None si no es válido."""
    try:
        return float(input(mensaje).strip())
    except ValueError:
        return None


def leer_numero_int(mensaje):
    """Lee un número entero desde consola; retorna None si no es válido."""
    try:
        return int(input(mensaje).strip())
    except ValueError:
        return None


def mostrar_mensaje(mensaje):
    """Imprime un mensaje o aviso en consola."""
    print(mensaje)


def mostrar_reporte_simulacion(sim):
    """Muestra el resultado de la simulación del producto."""
    print(
        f"Producto: {sim['nombre']} | "
        f"Precio sugerido: ${sim['precio_venta']:.2f} | "
        f"Punto Equilibrio: {sim['pe_unidades']} uds (${sim['pe_dinero']:.2f})"
    )


def mostrar_reporte_utilidad(proy):
    """Muestra la utilidad o pérdida proyectada."""
    print(f"Utilidad o pérdida proyectada ({proy['producto']}): ${proy['utilidad']:.2f}")