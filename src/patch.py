from dataclasses import dataclass

# Definición de la estructura de datos para los sensores.
@dataclass
class Sensores:
    TEMP_TURBINA: float
    TEMP_CONDENSADOR: float
    TEMP_AGUA_ENTRADA: float
    TEMP_AGUA_SALIDA: float
    PRESION_VAPOR: float
    PRESION_COMBUSTIBLE: float
    PRESION_ACEITE: float
    FLUJO_COMBUSTIBLE: float
    FLUJO_AGUA_ENFRIAMIENTO: float
    NIVEL_TANQUE_COMBUSTIBLE: float
    NIVEL_AGUA_CALDERA: float
    POTENCIA_GENERADA: float
    EFICIENCIA_TERMICA: float

# Definición de la estructura de datos para los actuadores.
@dataclass
class Actuadores:
    VALV_COMBUSTIBLE_PRINCIPAL: float
    VALV_VAPOR_TURBINA: float
    VALV_AGUA_ENFRIAMIENTO: float
    VALV_PURGA_CONDENSADOR: float
    BOMBA_COMBUSTIBLE: float
    BOMBA_AGUA_ALIMENTACION: float
    BOMBA_CIRCULACION: float
    VENTILADOR_TIRO_FORZADO: float
    VENTILADOR_TIRO_INDUCIDO: float
    DAMPER_AIRE_PRIMARIO: float
    DAMPER_AIRE_SECUNDARIO: float
    SETPOINT_TEMPERATURA: float
    SETPOINT_PRESION: float














def emergency_control_patch(sensores: Sensores, actuadores: Actuadores) -> Actuadores:
    """
    Sistema de control de emergencia basado en umbrales para mantener el sistema
    en un estado estable y de baja potencia.
    """

    print("--- INICIANDO CICLO DE CONTROL DE EMERGENCIA ---")



    # --- Control de Temperatura de la Turbina ---
    if sensores.TEMP_TURBINA > 500.0:
        # Si la temperatura es muy alta, reducimos la entrada de combustible y vapor.
        print("ALERTA: Temperatura de turbina alta. Reduciendo potencia.")
        actuadores.VALV_COMBUSTIBLE_PRINCIPAL = 40.0
        actuadores.VALV_VAPOR_TURBINA = 50.0
    elif sensores.TEMP_TURBINA < 480.0:
        # Si la temperatura es baja, aumentamos ligeramente para mantenerla.
        print("INFO: Temperatura de turbina baja. Ajustando ligeramente.")
        actuadores.VALV_COMBUSTIBLE_PRINCIPAL = 60.0
        actuadores.VALV_VAPOR_TURBINA = 70.0
    else:
        # Mantenemos un estado estable y de baja potencia.
        print("INFO: Temperatura de turbina en rango seguro.")
        actuadores.VALV_COMBUSTIBLE_PRINCIPAL = 50.0
        actuadores.VALV_VAPOR_TURBINA = 60.0

    # --- Control de Presión de Vapor ---
    if sensores.PRESION_VAPOR > 50.0:
        print("ALERTA: Presión de vapor alta. Reduciendo válvula de vapor.")
        actuadores.VALV_VAPOR_TURBINA = 45.0
    elif sensores.PRESION_VAPOR < 45.0:
        print("INFO: Presión de vapor baja. Abriendo ligeramente la válvula.")
        actuadores.VALV_VAPOR_TURBINA = 65.0

    # --- Control del Sistema de Enfriamiento ---
    if sensores.TEMP_CONDENSADOR > 45.0:
        print("ALERTA: Temperatura del condensador alta. Aumentando enfriamiento.")
        actuadores.VALV_AGUA_ENFRIAMIENTO = 70.0
        actuadores.BOMBA_CIRCULACION = 65.0
    else:
        print("INFO: Temperatura del condensador en rango seguro.")
        actuadores.VALV_AGUA_ENFRIAMIENTO = 50.0
        actuadores.BOMBA_CIRCULACION = 55.0

    # --- Control de Nivel de Agua en la Caldera ---
    if sensores.NIVEL_AGUA_CALDERA < 78.0:
        print("ALERTA: Nivel de agua en caldera bajo. Activando bomba de alimentación.")
        actuadores.BOMBA_AGUA_ALIMENTACION = 80.0
    else:
        print("INFO: Nivel de agua en caldera correcto.")
        actuadores.BOMBA_AGUA_ALIMENTACION = 40.0 # Mantenemos un flujo mínimo.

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

