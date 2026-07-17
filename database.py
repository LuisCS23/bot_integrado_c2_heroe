import pandas as pd

def simular_fuente_datos_criticos():
    """Crea una base de datos temporal de inventario de puestos fronterizos."""
    datos = {
        'Puesto_Vigilancia': ['PVF Concordia', 'PVF Bolognesi', 'PVF Tilali', 'PVF Chipi'],
        'Baterías_Radio': ['OK', 'CRÍTICO', 'OK', 'BAJO STOCK'],
        'Combustible_Galones': [120, 15, 95, 8],
        'Ultimo_Reporte': ['08:00', '11:30', '09:15', '14:20']
    }
    df = pd.DataFrame(datos)
    df.to_csv('monitoreo_tactico.csv', index=False)
    return df
 
# Inicializamos el archivo de datos del proyecto
simular_fuente_datos_criticos()
