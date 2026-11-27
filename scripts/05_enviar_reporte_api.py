import os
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
