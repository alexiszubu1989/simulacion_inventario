import pandas as pd
import numpy as np
import scipy.stats as stats

def calcular_financieros_unitarios(df_h_inv, df_h_ventas):
    """
    Calcula el costo y precio promedio unitario a partir de la historia.
    """
    # 1. Costo Unitario Promedio (Valor Inventario / Unidades Inventario)
    df_c = df_h_inv[df_h_inv['Unidades_Inv'] > 0].copy()
    df_c['Costo_U'] = df_c['Valor_Inv'] / df_c['Unidades_Inv']
    costos = df_c.groupby(['Material', 'Centro'])['Costo_U'].mean().reset_index()
    
    # 2. Precio de Venta Promedio (Valor Ventas / Unidades Vendidas)
    df_p = df_h_ventas[df_h_ventas['Unidades_Vendidas'] > 0].copy()
    df_p['Precio_U'] = df_p['Valor_Ventas'] / df_p['Unidades_Vendidas']
    precios = df_p.groupby(['Material', 'Centro'])['Precio_U'].mean().reset_index()
    
    # Unir ambas tablas
    df_fin = pd.merge(costos, precios, on=['Material', 'Centro'], how='outer').fillna(0)
    return df_fin

def simular_inventario_escenario(
    df_h_inv, df_h_ventas, df_inicial, df_forecast, df_prod, df_comp, df_target,
    escenario_demanda='Escenario_Base',
    nivel_servicio=0.95,
    tasa_mantenimiento_mensual=0.015 # Ej: 1.5% mensual (~18% anual de costo de capital)
):
    """
    Simulador S&OP valorizado. Combina el balance de masa físico con su impacto financiero.
    """
    resultados = []
    z_score = stats.norm.ppf(nivel_servicio)
    
    # Extraer los diccionarios financieros
    df_fin = calcular_financieros_unitarios(df_h_inv, df_h_ventas)
    
    # Consolidar planes futuros
    df_futuro = df_forecast[['Material', 'Centro', 'Periodo_Mes', 'Sigma_Proyectada', escenario_demanda]].copy()
    df_futuro.rename(columns={escenario_demanda: 'Demanda_Proyectada'}, inplace=True)
    
    df_futuro = pd.merge(df_futuro, df_prod, on=['Material', 'Centro', 'Periodo_Mes'], how='left').fillna(0)
    df_futuro = pd.merge(df_futuro, df_comp, on=['Material', 'Centro', 'Periodo_Mes'], how='left').fillna(0)
    df_futuro = pd.merge(df_futuro, df_target, on=['Material', 'Centro', 'Periodo_Mes'], how='left').fillna(0)
    
    # Traer los costos y precios al dataframe futuro
    df_futuro = pd.merge(df_futuro, df_fin, on=['Material', 'Centro'], how='left')
    
    grupos = df_futuro.groupby(['Material', 'Centro'])
    
    for (mat, cen), datos_futuros in grupos:
        datos_futuros = datos_futuros.sort_values('Periodo_Mes')
        
        # Obtener inventario inicial físico
        inv_actual = df_inicial[(df_inicial['Material']==mat) & (df_inicial['Centro']==cen)]['Unidades_Iniciales'].sum()
        
        for _, fila in datos_futuros.iterrows():
            mes = fila['Periodo_Mes']
            demanda = fila['Demanda_Proyectada']
            sigma = fila['Sigma_Proyectada']
            ingresos = fila['Ingreso_Prod'] + fila['Ingreso_Comp']
            target = fila['Target_Fisico']
            
            costo_u = fila['Costo_U']
            precio_u = fila['Precio_U']
            
            # 1. Cobertura Dinámica FÍSICA
            safety_stock = z_score * sigma
            
            # 2. Balance de Inventario FÍSICO
            disponible = inv_actual + ingresos
            venta_real = min(disponible, demanda)
            venta_perdida = demanda - venta_real
            inv_final = max(0, disponible - demanda)
            
            # 3. Lógica de Pedido
            gap_target = target - inv_final
            pedido_sugerido = max(0, gap_target)
            
            # 4. Impacto FINANCIERO
            valor_inv_final = inv_final * costo_u
            ingreso_perdido = venta_perdida * precio_u
            costo_mantenimiento = valor_inv_final * tasa_mantenimiento_mensual
            valor_pedido_sugerido = pedido_sugerido * costo_u
            
            resultados.append({
                'Escenario': escenario_demanda.split('_')[1],
                'Material': mat,
                'Centro': cen,
                'Periodo_Mes': mes,
                'Inv_Inicial_Und': inv_actual,
                'Ingreso_Total_Und': ingresos,
                'Demanda_Und': demanda,
                'Inv_Final_Proyectado_Und': inv_final,
                'Venta_Perdida_Und': venta_perdida,
                'Pedido_Sugerido_Und': pedido_sugerido,
                'Valor_Inventario_Final': valor_inv_final,
                'Costo_Mantenimiento': costo_mantenimiento,
                'Ingreso_Perdido_Riesgo': ingreso_perdido,
                'Capital_Requerido_Pedidos': valor_pedido_sugerido
            })
            
            inv_actual = inv_final
            
    return pd.DataFrame(resultados)