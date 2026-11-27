import os
import time
from datetime import datetime
from netmiko import ConnectHandler, NetmikoTimeoutException

def cargar_env():
    if os.path.exists(".env"):
        with open(".env") as f:
            for line in f:
                if "=" in line and not line.startswith("#"):
                    k, v = line.strip().split("=", 1)
                    os.environ[k] = v

cargar_env()
USER = os.getenv("SSH_USER", "admin")
PASS = os.getenv("SSH_PASS", "Cisco123!")

routers = [
    {"ip": "192.168.1.1", "hostname": "RTR-CORE-HUARAZ"},
    {"ip": "192.168.1.2", "hostname": "RTR-SUC-CARAZ"},
    {"ip": "192.168.1.3", "hostname": "RTR-SUC-CARHUAZ"},
    {"ip": "192.168.1.4", "hostname": "RTR-SUC-YUNGAY"},
    {"ip": "192.168.1.5", "hostname": "RTR-SUC-CHIMBOTE"}
]

os.makedirs("logs", exist_ok=True)
LOG_FILE = "logs/auditoria_noc.log"

def registrar_log(mensaje):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"[{timestamp}] {mensaje}\n"
    print(linea.strip())
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(linea)

for ronda in range(1, 4):
    registrar_log(f"--- INICIO RONDA DE MONITOREO #{ronda} ---")
    for r in routers:
        try:
            net_connect = ConnectHandler(device_type="cisco_ios", ip=r['ip'], username=USER, password=PASS, timeout=5)
            output_interfaces = net_connect.send_command("show ip interface brief")
            comandos_levantar = []
            for linea in output_interfaces.splitlines():
                if "down" in linea.lower():
                    partes = linea.split()
                    if len(partes) > 0:
                        intf = partes[0]
                        registrar_log(f"ALERTA: Interfaz {intf} caída en {r['hostname']}. Reparando...")
                        comandos_levantar.extend([f"interface {intf}", "no shutdown"])
            
            if comandos_levantar:
                net_connect.send_config_set(comandos_levantar)
                net_connect.save_config()
                registrar_log(f"REPARADO: Interfaces levantadas en {r['hostname']}")
            
            if r['hostname'] == "RTR-CORE-HUARAZ":
                output_ospf = net_connect.send_command("show ip ospf neighbor")
                vecinos_full = output_ospf.count("FULL")
                if vecinos_full < 4:
                    registrar_log(f"ALERTA CRÍTICA: RTR-CORE-HUARAZ tiene solo {vecinos_full}/4 vecinos OSPF activos.")
                else:
                    registrar_log("OK: RTR-CORE-HUARAZ tiene los 4 vecinos OSPF activos.")
            
            net_connect.disconnect()
        except (NetmikoTimeoutException, Exception) as e:
            registrar_log(f"ERROR CRÍTICO: Router {r['hostname']} ({r['ip']}) inalcanzable. Excepción: {e}")
            
    if ronda < 3:
        time.sleep(15)

registrar_log("--- FIN DE CICLO DE MONITOREO ---")
