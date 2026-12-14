HEAD
# Simulador Financiero en 3 Capas

## Integrantes
* Pablo Fabricio Benavides Roldan

## Objetivo del sistema
Desarrollar una solución informática modular que permita a los emprendedores registrar sus costos y calcular automáticamente precios sugeridos, determinar su punto de equilibrio y simular escenarios de rentabilidad, analizado como cómo la democratización de estas herramientas fortalece la sostenibilidad económica local.

## Descripción de funcionalidades
* **Capa 1 — Presentación (`presentacion.py`):** Muestra el menú interactivo de opciones (1 a 4), solicita y valida los datos ingresados por el usuario y muestra los reportes en consola.
* **Capa 2 — Lógica de negocio (`logica.py`):** Valida los parámetros financieros y ejecuta los cálculos de precio sugerido, punto de equilibrio (en unidades redondeadas hacia arriba y en dinero) y proyección de utilidad o pérdida.
* **Capa 3 — Datos en memoria (`datos.py`):** Almacena en memoria RAM durante la sesión activa los costos fijos, los productos simulados y el historial de proyecciones.
* **Control principal (`main.py`):** Coordina el bucle de ejecución del programa y comunica las tres capas.

## Fecha
13 de diciembre de 2026


f01d5ebec8c916c8198a919785ca554c760902c1
