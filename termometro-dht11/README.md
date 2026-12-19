# 🌡️ Termómetro con DHT11

Lee la **temperatura y la humedad** con un sensor DHT11 y las envía a la nube de
[Beebotte](https://beebotte.com), en el canal `IoT_House`, para verlas en un panel desde cualquier lugar.

**Nivel:** principiante · **Placa:** Raspberry Pi

## Materiales
- Raspberry Pi con Raspberry Pi OS
- Sensor DHT11 (o módulo DHT11 con resistencia incluida)
- Cables Dupont

## Conexión
| DHT11 | Raspberry Pi |
|---|---|
| VCC (+) | 3.3 V (pin 1) |
| DATA (out) | GPIO 11 (pin 23) |
| GND (-) | GND (pin 6) |

> Si usas el sensor suelto, de 4 patas, pon una resistencia de 10 kΩ entre VCC y DATA.

## Cómo ejecutarlo
```bash
pip install -r requirements.txt
export BEEBOTTE_ACCESS_KEY="tu-clave"
export BEEBOTTE_SECRET_KEY="tu-clave-secreta"
python main.py
```

Opciones: `--pin`, `--period` (segundos entre lecturas), `--canal`, `--once`.

### Probarlo sin hardware
```bash
python main.py --simulate --once
```
Usa valores inventados y no envía nada a internet.

## Salida de ejemplo
```
Temp=24.1°C  Humedad=55.3%
```
