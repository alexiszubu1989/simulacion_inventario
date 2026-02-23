import pandas as pd
import numpy as np
import os

# 1. Asegurar que la ruta existe
os.makedirs('data/raw', exist_ok=True)

print("Generando archivos Excel dummy...")
np.random.seed(42)
materiales = ['MAT-A', 'MAT-B']
centros = ['C-1000', 'C-2000']
fechas_hist = pd.date_range('2023-01-01', periods=12, freq='ME')

# --- TABLAS HISTÓRICAS ---
h_inv = [[m, c, f, np.random.randint(100, 500), np.random.randint(1000, 5000)] for m in materiales for c in centros for f in fechas_hist]
h_ven = [[m, c, f, np.random.randint(50, 150), np.random.randint(500, 1500)] for m in materiales for c in centros for f in fechas_hist]

pd.DataFrame(h_inv, columns=['Material', 'Centro', 'Fecha', 'Unidades_Inv', 'Valor_Inv']).to_excel('data/raw/1_hist_inventario.xlsx', index=False)
pd.DataFrame(h_ven, columns=['Material', 'Centro', 'Fecha', 'Unidades_Vendidas', 'Valor_Ventas']).to_excel('data/raw/2_hist_ventas.xlsx', index=False)

# --- FOTO ACTUAL ---
inv_ini = [[m, c, np.random.randint(200, 400)] for m in materiales for c in centros]
pd.DataFrame(inv_ini, columns=['Material', 'Centro', 'Unidades_Iniciales']).to_excel('data/raw/3_inv_inicial.xlsx', index=False)

# --- PROYECCIONES (Mes 1 al 12) ---
fcst, target, prod, comp = [], [], [], []
for m in materiales:
    for c in centros:
        for mes in range(1, 13):
            fcst.append([m, c, mes, np.random.randint(60, 130), np.random.randint(600, 1300)])
            target.append([m, c, mes, 300])
            prod.append([m, c, mes, np.random.choice([0, 100, 200])])
            comp.append([m, c, mes, np.random.choice([0, 50])])

pd.DataFrame(fcst, columns=['Material', 'Centro', 'Periodo_Mes', 'Unidades_Forecast', 'Valor_Forecast']).to_excel('data/raw/4_forecast_ventas.xlsx', index=False)
pd.DataFrame(target, columns=['Material', 'Centro', 'Periodo_Mes', 'Target_Fisico']).to_excel('data/raw/5_target_inv.xlsx', index=False)
pd.DataFrame(prod, columns=['Material', 'Centro', 'Periodo_Mes', 'Ingreso_Prod']).to_excel('data/raw/6_plan_produccion.xlsx', index=False)
pd.DataFrame(comp, columns=['Material', 'Centro', 'Periodo_Mes', 'Ingreso_Comp']).to_excel('data/raw/7_plan_compras.xlsx', index=False)

print("✅ Los 7 archivos .xlsx han sido creados en data/raw/")