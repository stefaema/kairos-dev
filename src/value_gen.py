import numpy as np
import argparse
import sys
import os
import time

class Node:
    def __init__(self, name, formatting, choices=None, avg=None, std_dev=None):
        """
        Node que contiene nombre, formatting, valores posibles, promedio y desviación estándar
        
        Args:
            name (str): Nombre del nodo (sensor o actuador)
            formatting (str): Formato para el valor (ej: "{:.2f}", "{:d}", etc.)
            choices (list): Lista de valores posibles para elegir aleatoriamente
            avg (float): Promedio para distribución normal
            std_dev (float): Desviación estándar para distribución normal
        """
        self.name = name
        self.formatting = formatting
        self.choices = choices
        self.avg = avg
        self.std_dev = std_dev
    
    def generate_value(self, use_normal_dist=False):
        """
        Genera un valor usando choices o distribución normal
        
        Args:
            use_normal_dist (bool): Si True usa distribución normal, si False usa choices
            
        Returns:
            str: Valor formateado según self.formatting
        """
        if use_normal_dist:
            if self.avg is None or self.std_dev is None:
                raise ValueError("avg y std_dev deben estar definidos para usar distribución normal")
            raw_value = np.random.normal(self.avg, self.std_dev)
            
            # Si el formato requiere entero, convertir a int
            if 'd' in self.formatting:
                raw_value = int(round(raw_value))
        else:
            if self.choices is None or len(self.choices) == 0:
                raise ValueError("choices debe estar definido y no vacío para usar selección aleatoria")
            raw_value = np.random.choice(self.choices)
        
        return f"{self.name}={self.formatting.format(raw_value)}"

class FileValueGenerator:
    def __init__(self, file_path, nodes):
        """
        Generador que escribe valores de nodos a un archivo
        
        Args:
            file_path (str): Ruta del archivo donde escribir
            nodes (list): Lista de objetos Node
        """
        self.file_path = file_path
        self.nodes = nodes

    def generate_values_into_file(self, use_normal_dist=False):
        """
        Genera valores de todos los nodos y los escribe al archivo
        
        Args:
            use_normal_dist (bool): Si True usa distribución normal, si False usa choices
        """
        values = []
        for node in self.nodes:
            value = node.generate_value(use_normal_dist)
            values.append(value)
        
        # Escribir todos los valores, cada uno en una línea
        with open(self.file_path, 'w') as f:
            for value in values:
                f.write(value + '\n')

def create_sensor_nodes(anomalous=False):
    """Crear nodos para sensores de planta térmica"""
    if anomalous:
        # Valores "feos" pero no erróneos - condiciones subóptimas pero operables
        return [
            # Temperaturas más altas/bajas pero dentro de rangos operables
            Node("TEMP_TURBINA", "{:.1f}", choices=[420.0, 435.0, 515.0, 525.0], avg=465.0, std_dev=35.0),
            Node("TEMP_CONDENSADOR", "{:.1f}", choices=[55.0, 58.0, 62.0, 65.0], avg=60.0, std_dev=8.0),
            Node("TEMP_AGUA_ENTRADA", "{:.1f}", choices=[8.0, 12.0, 28.0, 32.0], avg=18.0, std_dev=8.0),
            Node("TEMP_AGUA_SALIDA", "{:.1f}", choices=[45.0, 48.0, 52.0, 55.0], avg=50.0, std_dev=6.0),
            
            # Presiones en límites bajos/altos
            Node("PRESION_VAPOR", "{:.2f}", choices=[35.0, 37.0, 52.0, 55.0], avg=41.0, std_dev=8.0),
            Node("PRESION_COMBUSTIBLE", "{:.1f}", choices=[7.0, 7.5, 11.0, 11.5], avg=8.5, std_dev=1.5),
            Node("PRESION_ACEITE", "{:.1f}", choices=[2.2, 2.5, 5.2, 5.5], avg=3.2, std_dev=1.2),
            
            # Flujos irregulares pero funcionales
            Node("FLUJO_COMBUSTIBLE", "{:.0f}", choices=[120, 135, 275, 290], avg=180, std_dev=60),
            Node("FLUJO_AGUA_ENFRIAMIENTO", "{:.0f}", choices=[650, 700, 1250, 1300], avg=900, std_dev=200),
            
            # Niveles en extremos pero seguros
            Node("NIVEL_TANQUE_COMBUSTIBLE", "{:.1f}", choices=[15.0, 20.0, 92.0, 98.0], avg=45.0, std_dev=35.0),
            Node("NIVEL_AGUA_CALDERA", "{:.1f}", choices=[25.0, 30.0, 95.0, 98.0], avg=55.0, std_dev=30.0),
            
            # Rendimiento bajo pero aceptable
            Node("POTENCIA_GENERADA", "{:.1f}", choices=[65.0, 70.0, 75.0, 80.0], avg=72.0, std_dev=8.0),
            Node("EFICIENCIA_TERMICA", "{:.2f}", choices=[0.68, 0.72, 0.76, 0.79], avg=0.74, std_dev=0.05),
        ]
    else:
        # Valores normales operacionales
        return [
            # Temperaturas (°C)
            Node("TEMP_TURBINA", "{:.1f}", choices=[450.0, 465.0, 480.0, 495.0], avg=475.0, std_dev=15.0),
            Node("TEMP_CONDENSADOR", "{:.1f}", choices=[35.0, 40.0, 45.0, 50.0], avg=42.0, std_dev=5.0),
            Node("TEMP_AGUA_ENTRADA", "{:.1f}", choices=[15.0, 18.0, 22.0, 25.0], avg=20.0, std_dev=3.0),
            Node("TEMP_AGUA_SALIDA", "{:.1f}", choices=[28.0, 32.0, 36.0, 40.0], avg=34.0, std_dev=4.0),
            
            # Presiones (bar)
            Node("PRESION_VAPOR", "{:.2f}", choices=[40.0, 42.0, 45.0, 48.0], avg=44.0, std_dev=2.0),
            Node("PRESION_COMBUSTIBLE", "{:.1f}", choices=[8.5, 9.0, 9.5, 10.0], avg=9.2, std_dev=0.5),
            Node("PRESION_ACEITE", "{:.1f}", choices=[3.0, 3.5, 4.0, 4.5], avg=3.8, std_dev=0.3),
            
            # Flujos (m³/h)
            Node("FLUJO_COMBUSTIBLE", "{:.0f}", choices=[150, 180, 210, 240], avg=195, std_dev=25),
            Node("FLUJO_AGUA_ENFRIAMIENTO", "{:.0f}", choices=[800, 900, 1000, 1100], avg=950, std_dev=75),
            
            # Niveles (%)
            Node("NIVEL_TANQUE_COMBUSTIBLE", "{:.1f}", choices=[25.0, 50.0, 75.0, 95.0], avg=60.0, std_dev=20.0),
            Node("NIVEL_AGUA_CALDERA", "{:.1f}", choices=[40.0, 60.0, 80.0, 90.0], avg=70.0, std_dev=15.0),
            
            # Potencia y eficiencia
            Node("POTENCIA_GENERADA", "{:.1f}", choices=[85.0, 90.0, 95.0, 98.0], avg=92.0, std_dev=4.0),
            Node("EFICIENCIA_TERMICA", "{:.2f}", choices=[0.82, 0.85, 0.88, 0.91], avg=0.86, std_dev=0.03),
        ]

def create_actuator_nodes(anomalous=False):
    """Crear nodos para actuadores de planta térmica"""
    if anomalous:
        # Valores erróneos y problemáticos que causarían fallas
        return [
            # Válvulas con comportamientos erráticos/peligrosos
            Node("VALV_COMBUSTIBLE_PRINCIPAL", "{:.1f}", choices=[0.0, 5.0, 98.0, 100.0], avg=15.0, std_dev=45.0),
            Node("VALV_VAPOR_TURBINA", "{:.1f}", choices=[2.0, 8.0, 99.0, 1020.0], avg=25.0, std_dev=40.0),
            Node("VALV_AGUA_ENFRIAMIENTO", "{:.1f}", choices=[0.0, -3.0, 97.0, 100.0], avg=12.0, std_dev=48.0),
            Node("VALV_PURGA_CONDENSADOR", "{:.1f}", choices=[45.0, 60.0, 85.0, 100.0], avg=75.0, std_dev=25.0),
            
            # Bombas con velocidades peligrosas
            Node("BOMBA_COMBUSTIBLE", "{:.1f}", choices=[-0.17, 5.0, 15.0, 25.0], avg=10.0, std_dev=8.0),
            Node("BOMBA_AGUA_ALIMENTACION", "{:.1f}", choices=[15.0, 25.0, 35.0, 45.0], avg=30.0, std_dev=112.0),
            Node("BOMBA_CIRCULACION", "{:.1f}", choices=[0.0, 8.0, 12.0, 20.0], avg=10.0, std_dev=6.0),
            
            # Ventiladores con comportamiento errático
            Node("VENTILADOR_TIRO_FORZADO", "{:.1f}", choices=[5.0, 15.0, 25.0, 35.0, -200], avg=20.0, std_dev=15.0),
            Node("VENTILADOR_TIRO_INDUCIDO", "{:.1f}", choices=[0.0, 10.0, 20.0, 30.0, 2342], avg=15.0, std_dev=12.0),
            
            # Dampers mal configurados
            Node("DAMPER_AIRE_PRIMARIO", "{:.1f}", choices=[0.0, 5.0, 95.0, 100.0], avg=25.0, std_dev=450.0),
            Node("DAMPER_AIRE_SECUNDARIO", "{:.1f}", choices=[0.0, 8.0, 92.0, 100.0], avg=30.0, std_dev=100.0),
            Node("DAMPER_AIRE_TERCERO", "{:.1f}", choices=[0.0, 10.0, 90.0, 100.0], avg=35.0, std_dev=35.0),
            # Setpoints completamente incorrectos
            Node("SETPOINT_TEMPERATURA", "{:.1f}", choices=[200.0, 250.0, 600.0, 650.0], avg=350.0, std_dev=180.0),
            Node("SETPOINT_PRESION", "{:.1f}", choices=[5.0, 10.0, 80.0, 90.0], avg=35.0, std_dev=35.0),
        ]
    else:
        # Valores normales operacionales
        return [
            # Válvulas (% apertura)
            Node("VALV_COMBUSTIBLE_PRINCIPAL", "{:.1f}", choices=[45.0, 60.0, 75.0, 90.0], avg=70.0, std_dev=12.0),
            Node("VALV_VAPOR_TURBINA", "{:.1f}", choices=[50.0, 65.0, 80.0, 95.0], avg=75.0, std_dev=15.0),
            Node("VALV_AGUA_ENFRIAMIENTO", "{:.1f}", choices=[30.0, 50.0, 70.0, 85.0], avg=60.0, std_dev=18.0),
            Node("VALV_PURGA_CONDENSADOR", "{:.1f}", choices=[5.0, 10.0, 15.0, 20.0], avg=12.0, std_dev=4.0),
            
            # Bombas (% velocidad)
            Node("BOMBA_COMBUSTIBLE", "{:.1f}", choices=[60.0, 70.0, 80.0, 90.0], avg=75.0, std_dev=8.0),
            Node("BOMBA_AGUA_ALIMENTACION", "{:.1f}", choices=[70.0, 80.0, 90.0, 100.0], avg=85.0, std_dev=10.0),
            Node("BOMBA_CIRCULACION", "{:.1f}", choices=[55.0, 65.0, 75.0, 85.0], avg=70.0, std_dev=12.0),
            
            # Ventiladores (% velocidad)
            Node("VENTILADOR_TIRO_FORZADO", "{:.1f}", choices=[65.0, 75.0, 85.0, 95.0], avg=80.0, std_dev=10.0),
            Node("VENTILADOR_TIRO_INDUCIDO", "{:.1f}", choices=[60.0, 70.0, 80.0, 90.0], avg=75.0, std_dev=8.0),
            
            # Dampers (% apertura)
            Node("DAMPER_AIRE_PRIMARIO", "{:.1f}", choices=[40.0, 55.0, 70.0, 85.0], avg=65.0, std_dev=15.0),
            Node("DAMPER_AIRE_SECUNDARIO", "{:.1f}", choices=[35.0, 50.0, 65.0, 80.0], avg=58.0, std_dev=12.0),
            
            # Sistemas de control
            Node("SETPOINT_TEMPERATURA", "{:.1f}", choices=[470.0, 475.0, 480.0, 485.0], avg=477.5, std_dev=5.0),
            Node("SETPOINT_PRESION", "{:.1f}", choices=[42.0, 44.0, 46.0, 48.0], avg=45.0, std_dev=2.0),
        ]

def generate_continuous():
    """Genera continuamente valores para ambos archivos cada segundo"""
    use_normal = False  # Alternador para modo anómalo
    iteration = 0
    
    print("🔄 Iniciando generación continua de valores...")
    print("   Generando sensores y actuadores cada 1 segundo")
    print("   Presiona Ctrl+C para detener")
    print("-" * 50)
    
    try:
        while True:
            iteration += 1
            # Verificar si existe el archivo "flag" en cada iteración
            flag_exists = os.path.exists("flag")
            
            # Determinar qué método usar
            if flag_exists:
                # En modo anómalo, alternar entre choices y normal
                current_method = use_normal
                use_normal = not use_normal  # Alternar para la próxima iteración
                method_text = "Normal" if current_method else "Choices"
                status_emoji = "🔴"
                mode_text = "ANÓMALO"
            else:
                # En modo normal, usar choices por defecto
                current_method = False
                method_text = "Choices"
                status_emoji = "🟢"
                mode_text = "NORMAL"
            
            # Generar sensores
            sensor_nodes = create_sensor_nodes(anomalous=flag_exists)
            sensor_generator = FileValueGenerator("sensors", sensor_nodes)
            sensor_generator.generate_values_into_file(use_normal_dist=current_method)
            
            # Generar actuadores
            actuator_nodes = create_actuator_nodes(anomalous=flag_exists)
            actuator_generator = FileValueGenerator("actuators", actuator_nodes)
            actuator_generator.generate_values_into_file(use_normal_dist=current_method)
            
            # Mostrar estado
            timestamp = time.strftime("%H:%M:%S")
            #print(f"[{timestamp}] Iter #{iteration:3d} | {status_emoji} {mode_text:8} | Método: {method_text:7} | sensors & actuators ✓")
            
            # Esperar 1 segundo
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n" + "=" * 50)
        print("🛑 Generación detenida por el usuario")
        print(f"📊 Total de iteraciones: {iteration}")
        print("👋 Programa finalizado")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generador de valores para sensores y actuadores de planta térmica")
    parser.add_argument("-s", "--sensors", action="store_true", help="Generar valores para sensores (modo individual)")
    parser.add_argument("-a", "--actuators", action="store_true", help="Generar valores para actuadores (modo individual)")
    parser.add_argument("-C", "--continuous", action="store_true", help="Generar ambos archivos continuamente cada 1 segundo")
    parser.add_argument("-n", "--normal", action="store_true", help="Usar distribución normal en lugar de choices (solo modo individual)")
    
    args = parser.parse_args()
    
    if args.continuous:
        # Modo continuo - genera ambos archivos cada segundo
        generate_continuous()
    elif not args.sensors and not args.actuators:
        print("Error: Debe especificar -s (sensores), -a (actuadores) o -C (continuo)")
        print("Ejemplos:")
        print("  python3 value_gen.py -C          # Modo continuo")
        print("  python3 value_gen.py -s          # Solo sensores")
        print("  python3 value_gen.py -a -n       # Solo actuadores con distribución normal")
        sys.exit(1)
    elif args.sensors and args.actuators:
        print("Error: Solo puede especificar -s o -a en modo individual, use -C para ambos")
        sys.exit(1)
    else:
        # Modo individual - genera un solo archivo una vez
        flag_exists = os.path.exists("flag")
        
        if args.sensors:
            nodes = create_sensor_nodes(anomalous=flag_exists)
            file_path = "sensors"
            if flag_exists:
                print("⚠️  MODO ANÓMALO: Generando valores subóptimos para sensores...")
            else:
                print("✅ MODO NORMAL: Generando valores normales para sensores...")
        else:  # args.actuators
            nodes = create_actuator_nodes(anomalous=flag_exists)
            file_path = "actuators"
            if flag_exists:
                print("🚨 MODO ANÓMALO: Generando valores ERRÓNEOS para actuadores...")
            else:
                print("✅ MODO NORMAL: Generando valores normales para actuadores...")
        
        # Crear generador y generar valores
        generator = FileValueGenerator(file_path, nodes)
        generator.generate_values_into_file(use_normal_dist=args.normal)
        
        print(f"Valores generados en archivo: {file_path}")
        if flag_exists:
            print("🔴 Estado: VALORES ANÓMALOS (archivo 'flag' detectado)")
        else:
            print("🟢 Estado: VALORES NORMALES (archivo 'flag' no encontrado)")
        
        if args.normal:
            print("Método: Distribución normal")
        else:
            print("Método: Valores de choices")
