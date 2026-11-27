import os

# 1. Crear estructura de carpetas
folders = ["backups", "datos", "logs", "scripts"]
for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"[+] Carpeta creada: {folder}")

# 2. Archivo .env
with open(".env", "w", encoding="utf-8") as f:
    f.write("SSH_USER=admin\nSSH_PASS=Cisco123!\nAPI_TOKEN=Bearer_RedAndina_2026_Sec\nAPI_URL=https://httpbin.org/post\n")

# 3. Archivo .env.example
with open(".env.example", "w", encoding="utf-8") as f:
    f.write("SSH_USER=\nSSH_PASS=\nAPI_TOKEN=\nAPI_URL=\n")

# 4. Archivo .gitignore
with open(".gitignore", "w", encoding="utf-8") as f:
    f.write(".env\n__pycache__/\n*.log\nvenv/\nbackups/\ndatos/inventario_regional.json\n")

# 5. Archivo XML de inventario
xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<inventario>
    <router>
        <hostname>RTR-CORE-HUARAZ</hostname>
        <ip_gestion>192.168.1.1</ip_gestion>
        <sede>Huaraz</sede>
        <modelo>Cisco7200</modelo>
        <total_loopbacks>3</total_loopbacks>
    </router>
    <router>
        <hostname>RTR-SUC-CARAZ</hostname>
        <ip_gestion>192.168.1.2</ip_gestion>
        <sede>Caraz</sede>
        <modelo>Cisco7200</modelo>
        <total_loopbacks>3</total_loopbacks>
    </router>
    <router>
        <hostname>RTR-SUC-CARHUAZ</hostname>
        <ip_gestion>192.168.1.3</ip_gestion>
        <sede>Carhuaz</sede>
        <modelo>Cisco7200</modelo>
        <total_loopbacks>3</total_loopbacks>
    </router>
    <router>
        <hostname>RTR-SUC-YUNGAY</hostname>
        <ip_gestion>192.168.1.4</ip_gestion>
        <sede>Yungay</sede>
        <modelo>Cisco7200</modelo>
        <total_loopbacks>3</total_loopbacks>
    </router>
    <router>
        <hostname>RTR-SUC-CHIMBOTE</hostname>
        <ip_gestion>192.168.1.5</ip_gestion>
        <sede>Chimbote</sede>
        <modelo>Cisco7200</modelo>
        <total_loopbacks>3</total_loopbacks>
    </router>
</inventario>
"""
with open("datos/inventario_regional.xml", "w", encoding="utf-8") as f:
    f.write(xml_content)

# 6. Script 01
s1 = """import os
from netmiko import ConnectHandler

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
    {"device_type": "cisco_ios", "ip": "192.168.1.1", "username": USER, "password": PASS, "hostname": "RTR-CORE-HUARAZ", "lo10": "10.1.10.1", "lo20": "10.1.20.1", "lo30": "10.1.30.1"},
    {"device_type": "cisco_ios", "ip": "192.168.1.2", "username": USER, "password": PASS, "hostname": "RTR-SUC-CARAZ", "lo10": "10.2.10.1", "lo20": "10.2.20.1", "lo30": "10.2.30.1"},
    {"device_type": "cisco_ios", "ip": "192.168.1.3", "username": USER, "password": PASS, "hostname": "RTR-SUC-CARHUAZ", "lo10": "10.3.10.1", "lo20": "10.3.20.1", "lo30": "10.3.30.1"},
    {"device_type": "cisco_ios", "ip": "192.168.1.4", "username": USER, "password": PASS, "hostname": "RTR-SUC-YUNGAY", "lo10": "10.4.10.1", "lo20": "10.4.20.1", "lo30": "10.4.30.1"},
    {"device_type": "cisco_ios", "ip": "192.168.1.5", "username": USER, "password": PASS, "hostname": "RTR-SUC-CHIMBOTE", "lo10": "10.5.10.1", "lo20": "10.5.20.1", "lo30": "10.5.30.1"}
]

for r in routers:
    print(f"Conectando a {r['hostname']} ({r['ip']})...")
    try:
        net_connect = ConnectHandler(device_type=r['device_type'], ip=r['ip'], username=r['username'], password=r['password'])
        config_commands = [
            "interface Loopback10", f" ip address {r['lo10']} 255.255.255.255", f" description GESTION-{r['hostname']}",
            "interface Loopback20", f" ip address {r['lo20']} 255.255.255.255", f" description CLIENTES-{r['hostname']}",
            "interface Loopback30", f" ip address {r['lo30']} 255.255.255.255", f" description SERVICIOS-{r['hostname']}",
            "router ospf 1",
            " network 192.168.1.0 0.0.0.255 area 0",
            f" network {r['lo10']} 0.0.0.0 area 0",
            f" network {r['lo20']} 0.0.0.0 area 0",
            f" network {r['lo30']} 0.0.0.0 area 0"
        ]
        net_connect.send_config_set(config_commands)
        net_connect.save_config()
        print(f"OK: Aprovisionamiento exitoso en {r['hostname']}\\n")
        net_connect.disconnect()
    except Exception as e:
        print(f"ERROR en {r['hostname']}: {e}\\n")
"""
with open("scripts/01_aprovisionar_red.py", "w", encoding="utf-8") as f:
    f.write(s1)

# 7. Script 02
s2 = """import os
from datetime import datetime
from netmiko import ConnectHandler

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

os.makedirs("backups", exist_ok=True)
anio = datetime.now().strftime("%Y")

for r in routers:
    print(f"Extrayendo respaldos de {r['hostname']}...")
    try:
        net_connect = ConnectHandler(device_type="cisco_ios", ip=r['ip'], username=USER, password=PASS)
        running_config = net_connect.send_command("show running-config")
        routing_table = net_connect.send_command("show ip route")
        
        with open(f"backups/running_{r['hostname']}_{anio}.txt", "w", encoding="utf-8") as f:
            f.write(running_config)
        with open(f"backups/rutas_{r['hostname']}_{anio}.txt", "w", encoding="utf-8") as f:
            f.write(routing_table)
            
        print(f"OK: Respaldos generados para {r['hostname']}\\n")
        net_connect.disconnect()
    except Exception as e:
        print(f"ERROR en {r['hostname']}: {e}\\n")
"""
with open("scripts/02_backup_masivo.py", "w", encoding="utf-8") as f:
    f.write(s2)

# 8. Script 03
s3 = """import os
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
    linea = f"[{timestamp}] {mensaje}\\n"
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
"""
with open("scripts/03_vigilante_triggers.py", "w", encoding="utf-8") as f:
    f.write(s3)

# 9. Script 04
s4 = """import json
import xml.etree.ElementTree as ET

xml_path = "datos/inventario_regional.xml"
json_path = "datos/inventario_regional.json"

tree = ET.parse(xml_path)
root = tree.getroot()
routers_list = []

for router in root.findall('router'):
    hostname = router.find('hostname').text
    ip_gestion = router.find('ip_gestion').text
    sede = router.find('sede').text
    modelo = router.find('modelo').text
    total_loopbacks = int(router.find('total_loopbacks').text)
    
    if total_loopbacks != 3:
        raise ValueError(f"El router {hostname} no tiene exactamente 3 loopbacks.")
        
    routers_list.append({
        "hostname": hostname,
        "ip_gestion": ip_gestion,
        "sede": sede,
        "modelo": modelo,
        "total_loopbacks": total_loopbacks
    })

data_final = {"red_andina_inventario": routers_list}

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data_final, f, indent=4, ensure_ascii=False)

print(f"ETL exitoso: JSON guardado en '{json_path}'.")
"""
with open("scripts/04_etl_inventario.py", "w", encoding="utf-8") as f:
    f.write(s4)

# 10. Script 05
s5 = """import os
import json
import requests

def cargar_env():
    if os.path.exists(".env"):
        with open(".env") as f:
            for line in f:
                if "=" in line and not line.startswith("#"):
                    k, v = line.strip().split("=", 1)
                    os.environ[k] = v

cargar_env()
API_URL = os.getenv("API_URL", "https://httpbin.org/post")
API_TOKEN = os.getenv("API_TOKEN")
json_path = "datos/inventario_regional.json"

if not os.path.exists(json_path):
    raise FileNotFoundError(f"Ejecute primero 04_etl_inventario.py para generar {json_path}")

with open(json_path, 'r', encoding='utf-8') as f:
    inventario_data = json.load(f)

headers = {
    "Authorization": API_TOKEN,
    "Content-Type": "application/json"
}

print(f"Enviando datos hacia {API_URL}...")
response = requests.post(API_URL, headers=headers, json=inventario_data)

print(f"Código HTTP obtenido: {response.status_code}")
print("Respuesta recibida del servidor:")
print(response.json())
"""
with open("scripts/05_enviar_reporte_api.py", "w", encoding="utf-8") as f:
    f.write(s5)

print("¡Listo! Todo el proyecto se ha creado automáticamente.")