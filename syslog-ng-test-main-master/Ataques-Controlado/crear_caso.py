import requests
from datetime import datetime

thehive_url = "http://localhost:9000/api/alert"
api_key = "dIVmJS4fK9m7QxJdygdf6RpVhH2hxRa5"  # tu clave real

headers = {
    "Authorization": api_key,
    "Content-Type": "application/json"
}

alert = {
    "title": "Alerta de ataque detectado",
    "description": "Evento de ataque detectado en logs",
    "type": "external",
    "source": "Simulador",
    "sourceRef": f"ataque_{datetime.now().strftime('%Y%m%d%H%M%S')}",
    "artifacts": [
        {"dataType": "ip", "data": "192.168.1.100", "message": "IP atacante"}
    ]
}

response = requests.post(thehive_url, json=alert, headers=headers)
print(response.status_code)
print(response.text)
