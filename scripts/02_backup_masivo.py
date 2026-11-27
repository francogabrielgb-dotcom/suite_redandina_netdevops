import os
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
            
        print(f"OK: Respaldos generados para {r['hostname']}\n")
        net_connect.disconnect()
    except Exception as e:
        print(f"ERROR en {r['hostname']}: {e}\n")
