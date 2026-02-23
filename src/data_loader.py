import pandas as pd

def cargar_datos_reales(ruta_base='data/raw/'):
    """
    Lee los 7 archivos Excel desde la ruta especificada
    y los carga en DataFrames de pandas listos para el S&OP.
    """
    print(f"Buscando archivos Excel en la ruta: {ruta_base}")
    
    # 1. Leer históricos
    df_hist_inv = pd.read_excel(f'{ruta_base}1_hist_inventario.xlsx')
    df_hist_ventas = pd.read_excel(f'{ruta_base}2_hist_ventas.xlsx')
    
    # 2. Leer foto actual
    df_inv_ini = pd.read_excel(f'{ruta_base}3_inv_inicial.xlsx')
    
    # 3. Leer proyecciones futuras
    df_forecast = pd.read_excel(f'{ruta_base}4_forecast_ventas.xlsx')
    df_target = pd.read_excel(f'{ruta_base}5_target_inv.xlsx')
    df_prod = pd.read_excel(f'{ruta_base}6_plan_produccion.xlsx')
    df_comp = pd.read_excel(f'{ruta_base}7_plan_compras.xlsx')
    
    # --- LIMPIEZA Y FORMATEO ---
    # Asegurar que la columna Fecha sea tipo datetime (por si Excel la guardó como texto)
    df_hist_inv['Fecha'] = pd.to_datetime(df_hist_inv['Fecha'])
    df_hist_ventas['Fecha'] = pd.to_datetime(df_hist_ventas['Fecha'])
    
    # Rellenar posibles valores nulos con ceros en las unidades numéricas
    df_prod['Ingreso_Prod'] = df_prod['Ingreso_Prod'].fillna(0)
    df_comp['Ingreso_Comp'] = df_comp['Ingreso_Comp'].fillna(0)
    
    print("✅ Todas las tablas Excel han sido cargadas exitosamente.")
    
    return df_hist_inv, df_hist_ventas, df_inv_ini, df_forecast, df_target, df_prod, df_comp