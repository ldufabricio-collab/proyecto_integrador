def crear_almacen_memoria():
    """Inicializa las estructuras en memoria RAM durante la sesión activa."""
    return {
        "costos_fijos": 0.0,
        "productos": [],           # Lista de diccionarios con cada producto simulado
        "historial": [],           # Lista de diccionarios con cada proyección realizada
        "ultimo_producto": None    # Referencia al último producto simulado
    }


def guardar_costos_fijos(almacen, nuevos_costos):
    """Actualiza los costos fijos mensuales en memoria."""
    almacen["costos_fijos"] = float(nuevos_costos)


def guardar_producto(almacen, registro_producto):
    """Agrega un producto simulado al diccionario/lista en memoria."""
    almacen["productos"].append(registro_producto)
    almacen["ultimo_producto"] = registro_producto


def guardar_simulacion_historial(almacen, registro_historial):
    """Agrega una proyección de utilidad al historial en memoria."""
    almacen["historial"].append(registro_historial)