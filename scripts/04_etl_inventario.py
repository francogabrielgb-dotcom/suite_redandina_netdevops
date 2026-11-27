import json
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
