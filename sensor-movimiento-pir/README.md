# 🚶 Detector de movimiento (PIR)

Detecta movimiento con un sensor PIR, lo muestra en pantalla y guarda cada evento con su fecha y
hora en un archivo CSV. Opcionalmente hace sonar un zumbador.

**Nivel:** principiante · **Placa:** Raspberry Pi

## Materiales
- Raspberry Pi
- Sensor PIR HC-SR501
- Zumbador activo (opcional)
- Cables Dupont

## Conexión
| PIR | Raspberry Pi |
|---|---|
| VCC | 5 V (pin 2) |
| OUT | GPIO 4 (pin 7) |
| GND | GND (pin 6) |

Zumbador (opcional): positivo a GPIO 18 (pin 12) y negativo a GND.

> El HC-SR501 tiene dos potenciómetros para ajustar la sensibilidad y el tiempo de espera.
> Tarda unos 30 segundos en calibrarse al encenderlo.

## Cómo ejecutarlo
```bash
pip install -r requirements.txt
python main.py --buzzer 18
```

Opciones: `--pin`, `--buzzer`, `--archivo`, `--duracion`.

### Probarlo sin hardware
```bash
python main.py --simulate --duracion 10 --archivo prueba.csv
```

## Archivo generado
```
fecha_hora,evento
2026-12-19T10:15:02,movimiento
2026-12-19T10:15:40,movimiento
```
