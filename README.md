# Proyecto Simulación Inventario

## Objetivo del Proyecto
Este proyecto es un motor de simulación diseñado para facilitar la toma de decisiones en el ciclo de Planeación de Ventas y Operaciones (S&OP). Su propósito principal es proyectar los niveles de inventario a 12 meses, integrando datos históricos, pronósticos estadísticos, ingresos de producción confirmados y compras en tránsito.

A través del cálculo de pronósticos probabilísticos, el modelo genera múltiples escenarios de demanda (Base, Pesimista y Optimista). Con esto, determina dinámicamente el stock de seguridad necesario para cumplir con un nivel de servicio objetivo (ej. 95%) y valoriza el balance físico para estimar el capital de trabajo retenido (costo de mantenimiento) y el riesgo de ingresos por quiebres de stock (costo de escasez).

## Estructura del Proyecto
El repositorio sigue una arquitectura modular, separando los datos crudos de la lógica matemática para asegurar la escalabilidad.

    proyecto_sop_inventario/
    ├── data/
    │   ├── raw/                   # (Ignorado en Git) Archivos de entrada (ERP/Históricos)
    │   └── outputs/               # (Ignorado en Git) Resultados exportados
    ├── src/
    │   ├── data_loader.py         # Extracción, lectura y formateo de datos
    │   ├── forecasting.py         # Cálculo de volatilidad y escenarios probabilísticos
    │   └── motor_simulacion.py    # Balance de masa, lógica de pedidos y cálculo financiero
    ├── proyeccion_main.ipynb      # Cuaderno central de ejecución y visualización
    ├── .gitignore                 # Reglas de exclusión de control de versiones
    └── requirements.txt           # Dependencias del proyecto

## Guía de Instalación y Uso

### 1. Clonar el repositorio
Para descargar este proyecto en tu equipo local, abre la terminal y ejecuta los siguientes comandos:

    git clone https://github.com/tu-usuario/sop-inventory-simulation.git
    cd sop-inventory-simulation

*(Nota: Reemplaza la URL con la dirección real del repositorio).*

### 2. Preparar el entorno de trabajo
Se requiere Python instalado en el sistema. Es recomendable crear un entorno virtual antes de instalar las dependencias. Para instalar las librerías necesarias, ejecuta:

    pip install -r requirements.txt

### 3. Carga de datos
Para que el motor funcione, debes depositar tus extracciones de datos en la carpeta `data/raw/`. Los archivos deben ser en formato Excel (.xlsx) y respetar la estructura de columnas definida en el código:
* `1_hist_inventario.xlsx` y `2_hist_ventas.xlsx` (Historia para cálculo de costos y volatilidad).
* `3_inv_inicial.xlsx` (Foto actual del inventario).
* `4_forecast_ventas.xlsx`, `5_target_inv.xlsx`, `6_plan_produccion.xlsx`, `7_plan_compras.xlsx` (Planes a futuro).

### 4. Ejecución de la simulación
1. Abre el archivo `proyeccion_main.ipynb` en tu editor de código (se recomienda VS Code).
2. Ejecuta las celdas de forma secuencial.
3. El cuaderno leerá la información, calculará el cono de incertidumbre, ejecutará el balance mensual para cada escenario y mostrará el análisis de brechas.
4. Al finalizar, el sistema exportará una tabla plana consolidada en la ruta `data/outputs/proyeccion_inventario_12m.csv`. Esta tabla está optimizada para ser conectada a herramientas de como Power BI