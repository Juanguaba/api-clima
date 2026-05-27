import os

import requests
from dotenv import load_dotenv

load_dotenv()


def get_clima(ciudad):
    """Obtiene el clima actual de una ciudad usando la API de OpenWeatherMap.

    Args:
        ciudad (str): Nombre de la ciudad a consultar.

    Returns:
        dict: Diccionario con información del clima (temperatura, descripción,
              humedad) si la solicitud es exitosa.
        None: Si ocurre un error en la solicitud.

    Example:
        >>> resultado = get_clima("Bogota")
        >>> print(resultado["temperatura"])
        18.5
    """
    api_key = os.getenv("API_KEY")
    base_url = os.getenv("BASE_URL")
    units = os.getenv("UNITS", "metric")

    params = {
        "q": ciudad,
        "appid": api_key,
        "units": units,
        "lang": "es",
    }

    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        return {
            "ciudad": data["name"],
            "temperatura": data["main"]["temp"],
            "descripcion": data["weather"][0]["description"],
            "humedad": data["main"]["humidity"],
        }

    except requests.exceptions.RequestException as e:
        print(f"Error al consultar la API: {e}")
        return None