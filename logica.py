import math


def validar_rango_opcion(opcion):
    """Verifica que la opción del menú esté entre 1 y 4."""
    return opcion in (1, 2, 3, 4)


def validar_monto_no_negativo(valor):
    """Verifica que un monto o cantidad no sea negativo."""
    return valor >= 0


def validar_parametros_producto(costo_var, margen):
    """Valida costo variable >= 0 y margen en (0, 100) para evitar división por cero."""
    return costo_var >= 0 and 0 < margen < 100


def calcular_simulacion(nombre, costo_var, margen, costos_fijos):
    """Calcula precio sugerido y punto de equilibrio (unidades y dinero)."""
    precio_venta = costo_var / (1 - (margen / 100))
    margen_contribucion = precio_venta - costo_var

    if costos_fijos > 0 and margen_contribucion > 0:
        pe_unidades = math.ceil(costos_fijos / margen_contribucion)
        pe_dinero = pe_unidades * precio_venta
    else:
        pe_unidades = 0
        pe_dinero = 0.0

    return {
        "nombre": nombre,
        "costo_variable": float(costo_var),
        "margen": float(margen),
        "precio_venta": precio_venta,
        "pe_unidades": pe_unidades,
        "pe_dinero": pe_dinero,
    }


def calcular_utilidad(producto_simulado, unidades_est, costos_fijos):
    """Calcula ingresos estimados, costos totales y utilidad/pérdida proyectada."""
    precio_venta = producto_simulado["precio_venta"]
    costo_var = producto_simulado["costo_variable"]

    ingresos_est = unidades_est * precio_venta
    costos_totales = costos_fijos + (unidades_est * costo_var)
    utilidad = ingresos_est - costos_totales

    return {
        "producto": producto_simulado["nombre"],
        "unidades_est": unidades_est,
        "ingresos_est": ingresos_est,
        "costos_totales": costos_totales,
        "utilidad": utilidad,
    }