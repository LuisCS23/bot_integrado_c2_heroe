import schedule
import time
import threading

def auditoria_automatica_datos():
    """Función que el Scheduler ejecuta en paralelo para auditar la base de datos."""
    print("🔍 Scheduler ejecutando análisis forense de la base de datos...")
    
    # Lectura del estado de los datos (Enfoque Data-Driven)
    try:
        df = pd.read_csv('monitoreo_tactico.csv')
        
        # Filtrado analítico de anomalías (Batería crítica o Combustible menor a 20 galones)
        anomalias = df[(df['Baterías_Radio'] == 'CRÍTICO') | (df['Combustible_Galones'] < 20)]
        
        if not anomalias.empty:
            for _, fila in anomalias.iterrows():
                mensaje_alerta = (
                    f"⚠ [ALERTA DE SISTEMA CRÍTICO - SCHEDULER]\n"
                    f"--------------------------------------------------\n"
                    f"📍 Ubicación: {fila['Puesto_Vigilancia']}\n"
                    f"🔋 Estado Radio: {fila['Baterías_Radio']}\n"
                    f"⛽ Combustible: {fila['Combustible_Galones']} Galones\n"
                    f"🕒 Último Enlace: {fila['Ultimo_Reporte']}\n"
                    f"--------------------------------------------------\n"
                    f"🚨 ACCIÓN: Se requiere envío inmediato de soporte de telemática."
                )
                # Inyección proactiva en el canal de Telegram
                bot.send_message(CHAT_ID_MONITOREO, mensaje_alerta)
                time.sleep(1) # Delay de cortesía anti-spam
    except Exception as e:
        print(f"❌ Error en el hilo del Scheduler: {str(e)}")
 
# Configuración del Disparador del Proyecto: Evaluación cada 30 segundos
schedule.every(30).seconds.do(auditoria_automatica_datos)
