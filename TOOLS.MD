## get_weather
Servicio Meteorológico Externo

endpoint: https://api.open-meteo.com/v1/forecast
metodo get

## parametros 
latitude (float): Latitud de la ubicación
longitude (float): Longitud de la ubicación
current_weather (boolean): true

### peticion a la api
https://api.open-meteo.com/v1/forecast?latitude=32.5&longitude=-116.9&current_weather=true

### instrucciones
Cuando el usuario pregunte por algo relacionado al clima como temperatura o viento, debes realizar una petición GET a este endpoint usando las coordenadas proporcionadas.

### respuesta
Del JSON devuelto:
temperature: Temperatura actual en °C
windspeed: Velocidad del viento en km/h

### lo que devuelve 
El clima actual es de 22°C con vientos de 10 km/h.