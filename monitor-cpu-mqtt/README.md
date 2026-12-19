# 📡 Monitor del procesador por MQTT

Publica cada pocos segundos la **temperatura** y la **carga** del procesador de tu Raspberry Pi
en un broker MQTT, en formato JSON. Sirve para ver el estado de la placa desde otro equipo o desde
un panel como Node-RED o Home Assistant.

**Nivel:** intermedio · **Placa:** Raspberry Pi (o cualquier Linux)

## Materiales
- Raspberry Pi (o un equipo Linux)
- Un broker MQTT, por ejemplo [Mosquitto](https://mosquitto.org/) en tu red local

No necesita sensores externos: usa el sensor interno de temperatura de la placa.

## Cómo ejecutarlo
```bash
pip install -r requirements.txt
python main.py --broker 192.168.1.50
```

Si tu broker pide usuario y contraseña:
```bash
export MQTT_USER="usuario"
export MQTT_PASSWORD="clave"
```

Opciones: `--broker`, `--port`, `--topic` (prefijo), `--intervalo`, `--count`.

### Probarlo sin broker ni placa
```bash
python main.py --simulate --dry-run --count 3 --intervalo 0.1
```

## Mensaje publicado
Tópico: `iotlab/<nombre-del-equipo>/estado`

```json
{"host": "raspberrypi", "hora_utc": "2026-12-19T14:20:05+00:00", "cpu_temp_c": 51.2, "carga_1min": 0.34}
```

> Por privacidad, el broker por defecto es `localhost`. Si usas un broker público, ten en cuenta
> que cualquiera puede leer lo que publiques.
