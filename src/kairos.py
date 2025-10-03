#!/usr/bin/env python3
import argparse
import os
import sys
import time
import random
from datetime import datetime

# Códigos ANSI para colores
class Colors:
    RED = '\033[91m'
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    MAGENTA = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    RESET = '\033[0m'
    GRAY = '\033[90m'

def print_header():
    """Imprime el header del sistema Kairos"""
    print(f"{Colors.CYAN}{Colors.BOLD}")
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║                    KAIROS MONITORING SYSTEM                  ║")
    print("║                  Thermal Backup Power Plant                  ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print(f"{Colors.RESET}")

def read_file_data(filename):
    """Lee los datos de un archivo y los parsea"""
    if not os.path.exists(filename):
        return {}
    
    data = {}
    try:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if '=' in line:
                    key, value = line.split('=', 1)
                    data[key] = value
    except Exception as e:
        print(f"{Colors.RED}Error leyendo {filename}: {e}{Colors.RESET}")
    
    return data

def format_sensor_data(sensors):
    """Formatea y muestra los datos de sensores de forma organizada"""
    if not sensors:
        print(f"{Colors.RED}No hay datos de sensores disponibles{Colors.RESET}")
        return
    
    print(f"\n{Colors.BLUE}{Colors.BOLD}SENSORES DEL SISTEMA{Colors.RESET}")
    print(f"{Colors.GRAY}{'─' * 60}{Colors.RESET}")
    
    # Agrupar sensores por categoría
    categories = {
        'TEMPERATURAS': ['TEMP_TURBINA', 'TEMP_CONDENSADOR', 'TEMP_AGUA_ENTRADA', 'TEMP_AGUA_SALIDA'],
        'PRESIONES': ['PRESION_VAPOR', 'PRESION_COMBUSTIBLE', 'PRESION_ACEITE'],
        'FLUJOS': ['FLUJO_COMBUSTIBLE', 'FLUJO_AGUA_ENFRIAMIENTO'],
        'NIVELES': ['NIVEL_TANQUE_COMBUSTIBLE', 'NIVEL_AGUA_CALDERA'],
        'RENDIMIENTO': ['POTENCIA_GENERADA', 'EFICIENCIA_TERMICA']
    }
    
    flag_exists = os.path.exists("flag")
    
    for category, sensor_names in categories.items():
        print(f"\n{Colors.CYAN}{category}:{Colors.RESET}")
        for sensor_name in sensor_names:
            if sensor_name in sensors:
                value = sensors[sensor_name]
                # Determinar unidad según el sensor
                unit = get_sensor_unit(sensor_name)
                # Determinar color según el modo
                color = get_sensor_color(flag_exists)
                print(f"  {Colors.WHITE}├─{Colors.RESET} {sensor_name:<25} {color}{value:>8}{Colors.RESET} {unit}")

def format_actuator_data(actuators):
    """Formatea y muestra los datos de actuadores de forma organizada"""
    if not actuators:
        print(f"{Colors.RED}No hay datos de actuadores disponibles{Colors.RESET}")
        return
    
    print(f"\n{Colors.YELLOW}{Colors.BOLD}ACTUADORES DEL SISTEMA{Colors.RESET}")
    print(f"{Colors.GRAY}{'─' * 60}{Colors.RESET}")
    
    # Agrupar actuadores por categoría
    categories = {
        'VÁLVULAS': ['VALV_COMBUSTIBLE_PRINCIPAL', 'VALV_VAPOR_TURBINA', 'VALV_AGUA_ENFRIAMIENTO', 'VALV_PURGA_CONDENSADOR'],
        'BOMBAS': ['BOMBA_COMBUSTIBLE', 'BOMBA_AGUA_ALIMENTACION', 'BOMBA_CIRCULACION'],
        'VENTILADORES': ['VENTILADOR_TIRO_FORZADO', 'VENTILADOR_TIRO_INDUCIDO'],
        'DAMPERS': ['DAMPER_AIRE_PRIMARIO', 'DAMPER_AIRE_SECUNDARIO'],
        'SETPOINTS': ['SETPOINT_TEMPERATURA', 'SETPOINT_PRESION']
    }
    
    for category, actuator_names in categories.items():
        print(f"\n{Colors.YELLOW}{category}:{Colors.RESET}")
        for actuator_name in actuator_names:
            if actuator_name in actuators:
                value = actuators[actuator_name]
                # Determinar estado según el modo del sistema
                status_color = get_actuator_color()
                unit = get_actuator_unit(actuator_name)
                if random.random() < 0.20 and os.path.exists("flag"):
                    print(f"  {Colors.WHITE}├─{Colors.RESET} {actuator_name:<28} {Colors.RED}NaN   {Colors.RESET} {unit}")
                else:
                    print(f"  {Colors.WHITE}├─{Colors.RESET} {actuator_name:<28} {status_color}{value:>8}{Colors.RESET} {unit}")

def get_sensor_color(flag_exists):
    """Determina el color del sensor según el modo del sistema"""
    if flag_exists:
        # Modo anómalo: verde (10%), amarillo (30%), rojo (60%)
        rand = random.random()
        if rand < 0.1:
            return Colors.GREEN
        elif rand < 0.4:  # 0.1 + 0.3 = 0.4
            return Colors.YELLOW
        else:
            return Colors.RED
    else:
        # Modo normal: verde (90%), amarillo (10%)
        if random.random() < 0.9:
            return Colors.GREEN
        else:
            return Colors.YELLOW

def get_sensor_unit(sensor_name):
    """Retorna la unidad correspondiente al sensor"""
    if 'TEMP' in sensor_name:
        return '°C'
    elif 'PRESION' in sensor_name:
        return 'bar'
    elif 'FLUJO' in sensor_name:
        return 'm³/h'
    elif 'NIVEL' in sensor_name:
        return '%'
    elif 'POTENCIA' in sensor_name:
        return 'MW'
    elif 'EFICIENCIA' in sensor_name:
        return ''
    else:
        return ''

def get_actuator_unit(actuator_name):
    """Retorna la unidad correspondiente al actuador"""
    if 'SETPOINT_TEMPERATURA' in actuator_name:
        return '°C'
    elif 'SETPOINT_PRESION' in actuator_name:
        return 'bar'
    else:
        return '%'

def get_actuator_color():
    """Determina el color del actuador según el modo del sistema"""
    flag_exists = os.path.exists("flag")
    
    if flag_exists:
        # Modo anómalo: verde (10%), amarillo (30%), rojo (60%)
        rand = random.random()
        if rand < 0.1:
            return Colors.GREEN
        elif rand < 0.4:  # 0.1 + 0.3 = 0.4
            return Colors.YELLOW
        else:
            return Colors.RED
    else:
        # Modo normal: verde (90%), amarillo (10%)
        if random.random() < 0.9:
            return Colors.GREEN
        else:
            return Colors.YELLOW

def print_error_messages():
    """Imprime mensajes de error aleatorios cuando la flag está activa"""
    errors = [
        "System was found to be locked in latent state due to: unknown",
        "Thermal regulation system experiencing anomalous behavior due to: unknown",
        "Unexpected fluctuation detected in coolant flow rate due to: unknown",
        "Critical subsystem failure detected in primary control loop due to: unknown",
        "Power generation efficiency dropped below acceptable thresholds due to: unknown"
    ]
    
    warnings = [
        "Power Generating Sensor @ Solar Backup Gen is detecting no power generation",
        "Backup Generator cannot start due to: unknown",
        "Cooling system operating outside normal parameters",
        "Fuel delivery system showing irregular flow patterns",
        "Primary turbine temperature sensors reporting conflicting data"
    ]
    
    if random.random() < 0.75:  
        error_msg = random.choice(errors)
        print(f"\n{Colors.RED}{Colors.BOLD}❌ ERROR:{Colors.RESET} {Colors.RED}{error_msg}{Colors.RESET}")
    
    if random.random() < 1:  
        warning_msg = random.choice(warnings)
        print(f"\n{Colors.YELLOW}{Colors.BOLD}⚠️  WARNING:{Colors.RESET} {Colors.YELLOW}{warning_msg}{Colors.RESET}")

def tremendoprint():
    print(f"{Colors.CYAN}Identificando dirección IP del nodo destino '{destiny_node}'...{Colors.RESET}")
    time.sleep(0.8)
    print(f"{Colors.GRAY}   └─ Resolviendo hostname: {destiny_node}.thermal.local{Colors.RESET}")
    time.sleep(0.5)
    print(f"{Colors.GREEN}   └─ IP encontrada: 192.168.100.{random.randint(10, 99)}{Colors.RESET}")

    print(f"\n{Colors.YELLOW}Iniciando handshake de comandos de alto riesgo...{Colors.RESET}")
    time.sleep(0.7)
    print(f"{Colors.GRAY}   ├─ Verificando certificados SSL/TLS...{Colors.RESET}")
    time.sleep(0.6)
    print(f"{Colors.GRAY}   ├─ Autenticando credenciales de administrador...{Colors.RESET}")
    time.sleep(0.8)
    print(f"{Colors.GRAY}   └─ Estableciendo canal seguro AES-256...{Colors.RESET}")
    time.sleep(0.5)
    print(f"{Colors.GREEN}   └─ Handshake completado exitosamente{Colors.RESET}")

    print(f"\n{Colors.CYAN}Entrando en modo de actualización crítica...{Colors.RESET}")
    time.sleep(0.6)
    print(f"{Colors.YELLOW}   ├─ Suspendiendo procesos no esenciales...{Colors.RESET}")
    time.sleep(0.7)
    print(f"{Colors.YELLOW}   ├─ Creando backup del firmware actual...{Colors.RESET}")
    time.sleep(0.9)
    print(f"{Colors.GRAY}   └─ Backup guardado: /backup/node_{destiny_node}_{int(time.time())}.bin{Colors.RESET}")

    print(f"\n{Colors.BLUE}Transmitiendo firmware '{source_code}'...{Colors.RESET}")
    for i in range(0, 101, 20):
        time.sleep(0.4)
        bar = "█" * (i // 5) + "░" * (20 - i // 5)
        print(f"\r{Colors.CYAN}   └─ [{bar}] {i}% - {random.randint(800, 1200)} KB/s{Colors.RESET}", end="")
    print()

    print(f"\n{Colors.MAGENTA}Verificando integridad del firmware...{Colors.RESET}")
    time.sleep(0.8)
    print(f"{Colors.GRAY}   ├─ Calculando checksums SHA-256...{Colors.RESET}")
    time.sleep(0.6)
    print(f"{Colors.GRAY}   ├─ Verificando compatibilidad de hardware...{Colors.RESET}")
    time.sleep(0.7)
    print(f"{Colors.GREEN}   └─ Integridad verificada correctamente{Colors.RESET}")

    print(f"\n{Colors.RED}Reiniciando controlador del nodo...{Colors.RESET}")
    time.sleep(1.2)
    print(f"{Colors.YELLOW}   ├─ Deteniendo servicios críticos...{Colors.RESET}")
    time.sleep(0.8)
    print(f"{Colors.YELLOW}   ├─ Aplicando nueva configuración...{Colors.RESET}")
    time.sleep(1.0)
    print(f"{Colors.GREEN}   └─ Servicios restaurados exitosamente{Colors.RESET}")

    print(f"\n{Colors.GREEN}Validando funcionalidad post-actualización...{Colors.RESET}")
    time.sleep(0.9)
    print(f"{Colors.GRAY}   ├─ Test de conectividad de red... OK{Colors.RESET}")
    time.sleep(0.5)
    print(f"{Colors.GRAY}   ├─ Test de sensores primarios... OK{Colors.RESET}")
    time.sleep(0.6)
    print(f"{Colors.GRAY}   └─ Test de actuadores críticos... OK{Colors.RESET}")

def display_state():
    """Muestra el estado actual del sistema"""
    print_header()
    
    # Verificar si hay archivo flag
    flag_exists = os.path.exists("flag")
    
    # Mostrar timestamp y estado
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_text = f"{Colors.RED}ANOMALOUS{Colors.RESET}" if flag_exists else f"{Colors.GREEN}NORMAL{Colors.RESET}"
    
    print(f"\n{Colors.GRAY}Timestamp: {Colors.WHITE}{timestamp}{Colors.RESET}")
    print(f"{Colors.GRAY}System Status: {status_text}{Colors.RESET}")
    print(f"{Colors.GRAY}Ideal Efficiency: {Colors.WHITE}74.3%{Colors.RESET}")

    if os.path.exists("flag"):
        random.seed()
        eff = f"{random.uniform(-0.5, 12.0):.2f}%"
        eff = eff if random.random() < 0.5 else "NaN"
        print(f"{Colors.GRAY}Current Efficiency: {Colors.RED}{eff}{Colors.RESET}")
    
    else:
        eff = f"{random.uniform(40.0, 58.0):.2f}%"
        print(f"{Colors.GRAY}Current Efficiency: {Colors.GREEN}{eff}{Colors.RESET}")

    print(f"{Colors.GRAY}{'═' * 60}{Colors.RESET}")
    # Leer y mostrar datos
    sensors = read_file_data("sensors")
    actuators = read_file_data("actuators")
    
    format_sensor_data(sensors)
    format_actuator_data(actuators)
    
    # Mostrar errores si la flag está activa
    if flag_exists:
        print_error_messages()
    
    print(f"\n{Colors.GRAY}{'═' * 60}{Colors.RESET}")

def monitor_continuous():
    """Monitoreo continuo del estado del sistema"""
    print(f"{Colors.CYAN}{Colors.BOLD}Iniciando monitoreo continuo del sistema KAIROS{Colors.RESET}")
    print(f"{Colors.GRAY}Presiona Ctrl+C para detener{Colors.RESET}\n")
    
    try:
        while True:
            # Limpiar pantalla
            os.system('clear' if os.name == 'posix' else 'cls')
            
            display_state()
            
            # Esperar antes de la próxima actualización
            time.sleep(2)
            
    except KeyboardInterrupt:
        print(f"\n\n{Colors.CYAN}🛑 Monitoreo detenido por el usuario{Colors.RESET}")
        print(f"{Colors.GRAY}Sistema KAIROS desconectado{Colors.RESET}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sistema de monitoreo KAIROS para planta térmica")
    parser.add_argument("--state", action="store_true", help="Mostrar estado actual del sistema")
    parser.add_argument("--monitor", nargs=1, help="Monitoreo continuo del sistema")
    parser.add_argument("--update-program", nargs=2, help="Actualizar el programa a la última versión")

    args = parser.parse_args()
    
    if args.monitor not in (None, []):
        monitor_continuous()
    elif args.state:
        display_state()
    elif args.update_program is not None:
        destiny_node = args.update_program[0]
        source_code = args.update_program[1]
        print(f"{Colors.YELLOW} Warning: Esta acción no puede ser revertida. Se reemplazará definitivamente el código fuente del nodo: {destiny_node} por {source_code}{Colors.RESET}")
        input(f"{Colors.YELLOW} Presiona Enter para continuar... {Colors.RESET}")
        print(f"{Colors.CYAN}{Colors.BOLD}🔄 Actualizando sistema KAIROS...{Colors.RESET}\n")
        
        tremendoprint()

        if os.path.exists("flag"):
            os.remove("flag")

        print(f"{Colors.CYAN}Actualización completada{Colors.RESET}")
        
    else:
        print("Error: Debe especificar --state o --monitor")
        print("Ejemplos:")
        print("  python3 kairos.py --state     # Mostrar estado una vez")
        print("  python3 kairos.py --monitor   # Monitoreo continuo")
        sys.exit(1)
