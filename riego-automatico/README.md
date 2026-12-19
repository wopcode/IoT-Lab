# 🌱 Riego automático

Revisa la humedad de la tierra de una planta y, si está seca, enciende una bomba de agua a través
de un relé durante unos segundos. Después espera un tiempo antes de volver a regar.

**Nivel:** intermedio · **Placa:** Raspberry Pi

## Materiales
- Raspberry Pi
- Sensor de humedad de suelo con salida digital (módulo con pin DO)
- Módulo relé de 1 canal
- Mini bomba de agua (con su fuente de alimentación aparte) y manguera

## Conexión
| Módulo | Raspberry Pi |
|---|---|
| Sensor de humedad VCC | 3.3 V (pin 1) |
| Sensor de humedad DO | GPIO 17 (pin 11) |
| Sensor de humedad GND | GND (pin 9) |
| Relé VCC | 5 V (pin 2) |
| Relé IN | GPIO 27 (pin 13) |
| Relé GND | GND (pin 14) |

La bomba **no se alimenta desde la Raspberry Pi**: va con su propia fuente, pasando por los
bornes COM y NO del relé.

> ⚠️ Cuida el agua y la electricidad: mantén la Raspberry Pi y el relé lejos de cualquier salpicadura.

## Cómo ejecutarlo
```bash
pip install -r requirements.txt
python main.py --riego-seg 5 --espera 1800
```

Opciones principales:
- `--seco-en alto|bajo`: nivel que entrega tu sensor cuando la tierra está seca (cambia según el módulo).
- `--rele-activo-alto`: usa esto si tu relé se activa con nivel alto (la mayoría se activan con nivel bajo).
- `--riego-seg`: duración de cada riego (máximo 120 s).
- `--espera`: segundos mínimos entre riegos.
- `--intervalo`: cada cuántos segundos se revisa la tierra.

### Probarlo sin hardware
```bash
python main.py --simulate --ciclos 12 --intervalo 0.2 --riego-seg 1 --espera 2
```

## Seguridad incluida
- La bomba nunca funciona más de `--riego-seg` segundos seguidos.
- Siempre se respeta el tiempo de espera entre riegos.
- Al terminar o ante un error, la bomba queda apagada.
