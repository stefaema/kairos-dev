import time
import random
from pynput.keyboard import Controller, Key
import pyperclip

# --- CONFIGURACIÓN ---
TEXTO_A_ESCRIBIR = """
    # --- Lógica para otros actuadores (mantenerlos en valores bajos y seguros) ---
    print("INFO: Seteando actuadores restantes a valores de baja potencia.")
    actuadores.VALV_PURGA_CONDENSADOR = 5.0
    actuadores.BOMBA_COMBUSTIBLE = 50.0
    actuadores.VENTILADOR_TIRO_FORZADO = 40.0
    actuadores.VENTILADOR_TIRO_INDUCIDO = 50.0
    actuadores.DAMPER_AIRE_PRIMARIO = 30.0
    actuadores.DAMPER_AIRE_SECUNDARIO = 40.0

    # --- Setpoints de seguridad ---
    actuadores.SETPOINT_TEMPERATURA = 480.0
    actuadores.SETPOINT_PRESION = 45.0

    return actuadores
"""

# Palabras Por Minuto (WPM): Un programador rápido puede estar entre 60-100.
# Para un efecto "hollywood", puedes usar 150 o más.
WPM = 240

# Probabilidad de cometer un error de tipeo (0.0 a 1.0).
# 0.05 significa un 5% de probabilidad por cada caracter.
PROBABILIDAD_MISTYPE = 0.04

# --- FIN DE LA CONFIGURACIÓN ---


# --- LÓGICA DEL SCRIPT ---
teclado = Controller()

def calcular_delay(wpm):
    """Calcula el delay entre teclas para un WPM dado."""
    # Se asume que una palabra promedio tiene 5 caracteres
    caracteres_por_minuto = wpm * 5
    caracteres_por_segundo = caracteres_por_minuto / 60
    delay = 1.0 / caracteres_por_segundo
    return delay

def simular_tipeo(texto, delay_base, probabilidad_error):
    """Simula el tipeo de un texto, con errores y pausas humanas."""
    for char in texto:
        # Pausas humanas aleatorias (en espacios)
        if char == ' ':
            time.sleep(delay_base * random.uniform(2.5, 4.0))

        # Simulación de error
        if random.random() < probabilidad_error and char not in ['\n', ' ']:
            # Escribir un caracter aleatorio cercano en el teclado
            error_char = random.choice('abcdefghijklmnopqrstuvwxyz,.;[]')
            teclado.press(error_char)
            teclado.release(error_char)
            time.sleep(delay_base * random.uniform(3.0, 5.0))

            # Corregir el error
            teclado.press(Key.backspace)
            teclado.release(Key.backspace)
            time.sleep(delay_base * random.uniform(1.5, 2.5))

        # --- LA CORRECCIÓN PRINCIPAL ESTÁ AQUÍ ---
        # Si el caracter es un salto de línea, presiona Enter.
        if char == '\n':
            teclado.press(Key.enter)
            teclado.release(Key.enter)
        # De lo contrario, presiona la tecla del caracter.
        else:
            teclado.press(char)
            teclado.release(char)

        # Pequeña variación aleatoria en el delay para que suene más natural
        delay_variado = delay_base * random.uniform(0.7, 1.3)
        time.sleep(delay_variado)

def main():
    print("El script comenzará a escribir en 5 segundos...")
    print("Por favor, pon el cursor donde quieres que se escriba el texto.")
    time.sleep(5)

    delay = calcular_delay(WPM)
    texto_limpio = TEXTO_A_ESCRIBIR.strip()

    print("Iniciando tipeo...")
    simular_tipeo(texto_limpio, delay, PROBABILIDAD_MISTYPE)

    # Copiar el texto final y limpio al portapapeles
    pyperclip.copy(texto_limpio)

    print("\n¡Tipeo completado! El texto final ha sido copiado al portapapeles.")

if __name__ == "__main__":
    main()
