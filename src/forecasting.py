import pandas as pd
import numpy as np
import scipy.stats as stats

def generar_escenarios_probabilisticos(df_hist_ventas, horizonte=12):
    """
    Calcula la media y la desviación estándar histórica para proyectar
    3 escenarios de demanda: Base (Media), Pesimista (P10), Optimista (P90).
    """
    resultados = []
    grupos = df_hist_ventas.groupby(['Material', 'Centro'])
    
    z_pesimista = stats.norm.ppf(0.10) # ~ -1.28
    z_optimista = stats.norm.ppf(0.90) # ~ +1.28
    
    for (mat, cen), datos in grupos:
        datos = datos.sort_values('Fecha')
        
        # Pronóstico Base (Promedio móvil simple de últimos 6 meses)
        media_mensual = datos['Unidades_Vendidas'].tail(6).mean()
        sigma_mensual = datos['Unidades_Vendidas'].std()
        
        if pd.isna(sigma_mensual) or sigma_mensual == 0:
            sigma_mensual = media_mensual * 0.25 # Asumir 25% CV si no hay datos
            
        for mes in range(1, horizonte + 1):
            # La incertidumbre crece con el tiempo (Raíz de T)
            sigma_proyectada = sigma_mensual * np.sqrt(mes)
            
            fcst_base = media_mensual
            fcst_pes = max(0, media_mensual + (z_pesimista * sigma_proyectada))
            fcst_opt = max(0, media_mensual + (z_optimista * sigma_proyectada))
            
            resultados.append({
                'Material': mat,
                'Centro': cen,
                'Periodo_Mes': mes,
                'Sigma_Proyectada': sigma_proyectada,
                'Escenario_Base': int(fcst_base),
                'Escenario_Pesimista': int(fcst_pes),
                'Escenario_Optimista': int(fcst_opt)
            })
            
    return pd.DataFrame(resultados)