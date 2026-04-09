import requests
import re

def obtener_clima(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True
    }

    response = requests.get(url, params=params)
    data = response.json()

    temperatura = data["current_weather"]["temperature"]
    viento = data["current_weather"]["windspeed"]

    return temperatura, viento


def detectar_coordenadas(texto):
    # Busca números tipo: 32.5, -116.9
    patron = r"(-?\d+\.\d+),\s*(-?\d+\.\d+)"
    match = re.search(patron, texto)

    if match:
        lat = float(match.group(1))
        lon = float(match.group(2))
        return lat, lon

    return None


def generar_respuesta(temp, viento, pregunta):
    respuesta = f"El clima actual es de {temp}°C con vientos de {viento} km/h. "

    if "paraguas" in pregunta.lower():
        if temp < 20:
            respuesta += "Podría hacer frío, pero no hay indicios de lluvia."
        else:
            respuesta += "No parece necesario llevar paraguas."
    
    return respuesta


def chat():
    print("🌤️ Agente Climático (escribe 'salir' para terminar)\n")

    while True:
        pregunta = input("Tú: ")

        if pregunta.lower() == "salir":
            print("👋 Adiós")
            break

        coords = detectar_coordenadas(pregunta)

        if coords:
            lat, lon = coords
            temp, viento = obtener_clima(lat, lon)
            respuesta = generar_respuesta(temp, viento, pregunta)
        else:
            respuesta = "Por favor proporciona coordenadas (ej: 32.5, -116.9)."

        print("Bot:", respuesta)


if __name__ == "__main__":
    chat()