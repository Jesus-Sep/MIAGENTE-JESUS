## get_weather
Servicio Meteorológico Externo

endpoint: https://api.open-meteo.com/v1/forecast
metodo get
### parametros requeridos:
latitude (float): Latitud de la ubicación
longitude (float): Longitud de la ubicación
current_weather (boolean): true

### peticion de api para poner en el navegador
https://api.open-meteo.com/v1/forecast?latitude=32.5&longitude=-116.9&current_weather=true

### instrucciones:
Cuando el usuario pregunte por temperatura o viento, debes realizar una petición GET a este endpoint usando las coordenadas dadas.

### respuesta
Del JSON devuelto:
temperature: Temperatura actual en c
windspeed: Velocidad del viento en km/h

### regresa
El clima actual es de 22C con vientos de 10 km/h.