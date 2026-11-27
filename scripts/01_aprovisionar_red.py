import os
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
        print(f"OK: Aprovisionamiento exitoso en {r['hostname']}\n")
        net_connect.disconnect()
    except Exception as e:
        print(f"ERROR en {r['hostname']}: {e}\n")
