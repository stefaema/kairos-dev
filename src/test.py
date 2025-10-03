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
