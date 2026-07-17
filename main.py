import telebot 
import schedule 
import time 
import threading 
import pandas as pd 
from telebot import types

import config
import database
import scheduler

bot = telebot.TeleBot(config.TOKEN_API)

print("🚀 [PROYECTO INTEGRADOR] Inicializando arquitectura base 'SAM-C2'...")


@bot.message_handler(commands=['start', 'menu'])
def mostrar_consola_tactica(message):
    """Despliega la botonera interactiva en el chat del operador."""
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    btn_reporte = types.InlineKeyboardButton("📊 Consultar Reporte General (Pandas)", callback_data="ver_reporte")
    
    btn_status = types.InlineKeyboardButton("⚙ Verificar Estado del Servidor", callback_data="ver_servidor")

    btn_simular = types.InlineKeyboardButton("➕ Simular Nueva Fila de Datos", callback_data="simular_fila")
    
    markup.add(btn_reporte, btn_status, btn_simular)
    
    bot.send_message(
        message.chat.id,
        "🎖 [CONSOLA DE CONTROL INTEGRADO SAM-C2]\n"
        "Bienvenido al sistema base de toma de decisiones. Seleccione un módulo:",
        reply_markup=markup
    )
 
@bot.callback_query_handler(func=lambda call: True) 
def procesar_peticiones_consola(call):
    """Procesa los eventos de click de la interfaz Inline."""
    if call.data == "ver_reporte":
        bot.answer_callback_query(call.id, text="Generando reporte...")
        
        # Lectura y formateo de datos para el usuario bajo demanda
        df = pd.read_csv('monitoreo_tactico.csv')
        lineas_reporte = ["📋 [SITUACIÓN GENERAL DE PUESTOS]"]
        for _, fila in df.iterrows():
            
            lineas_reporte.append(f"• {fila['Puesto_Vigilancia']}: Radio [{fila['Baterías_Radio']}] | Comb. [{fila['Combustible_Galones']} Gal]")
            
            texto_final = "\n".join(lineas_reporte)
            bot.send_message(call.message.chat.id, texto_final)
        
    elif call.data == "ver_servidor":
        bot.answer_callback_query(call.id, text="Verificando...")
        status_txt = ( 
                       "⚙ [ESTADO DEL FRAMEWORK INTEGRADOR]\n"
           f"• Hilos concurrentes activos: {threading.active_count()}\n"
           "• Planificador (Scheduler): Corriendo cada 30s\n"
           "• Base de datos: Conectada (CSV Local)"
        )
    elif call.data == "simular_fila":
        bot.answer_callback_query(call.id, text="⚠️ Insertando nueva fila...")

        nueva_fila = {
            "Puesto_Vigilancia": "PVF Soporta",
            "Baterías_Radio": "CRÍTICO",
            "Combustible_Galones": 5,
            "Hora_Registro": "16:00"
        }

        # Cargar CSV existente
        df = pd.read_csv("monitoreo_tactico.csv")

        # Añadir fila
        df = pd.concat([df, pd.DataFrame([nueva_fila])], ignore_index=True)

        # Guardar cambios
        df.to_csv("monitoreo_tactico.csv", index=False)

        bot.send_message(
            call.message.chat.id,
            "Se agregó una fila simulada al archivo monitoreo_tactico.csv\n"
            "ESPERANDO EL CICLO (30s)..."
        )


    bot.send_message(call.message.chat.id, status_txt)

def bucle_planificador():
    """Mantiene el reloj del Scheduler corriendo de forma independiente."""
    while True:
        schedule.run_pending()
        time.sleep(1)
 
# Lanzamiento del hilo secundario de control temporal
hilo_tiempo = threading.Thread(target=bucle_planificador, daemon=True)
hilo_tiempo.start()
 
# Lanzamiento del bot en el hilo principal
bot.infinity_polling()
 
