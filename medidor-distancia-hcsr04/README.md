# 📏 Medidor de distancia (HC-SR04)

Mide la distancia a un objeto con el sensor ultrasónico HC-SR04 y avisa cuando algo está más
cerca de un límite. Sirve de base para un sensor de estacionamiento o un medidor de nivel de agua.

**Nivel:** intermedio · **Placa:** Raspberry Pi

## Materiales
- Raspberry Pi
- Sensor ultrasónico HC-SR04
- 1 resistencia de 1 kΩ y 1 de 2 kΩ (divisor de voltaje)
- Zumbador (opcional)

## Conexión
| HC-SR04 | Raspberry Pi |
|---|---|
| VCC | 5 V (pin 2) |
| TRIG | GPIO 23 (pin 16) |
| ECHO | GPIO 24 (pin 18), **a través de un divisor de voltaje** |
| GND | GND (pin 6) |

> ⚠️ El pin ECHO entrega 5 V y los GPIO de la Raspberry Pi soportan solo 3.3 V. Usa un divisor
> de voltaje: ECHO → 1 kΩ → GPIO 24, y desde ese punto 2 kΩ a GND.

## Cómo ejecutarlo
```bash
pip install -r requirements.txt
python main.py --umbral 20 --buzzer 18
```

Opciones: `--trig`, `--echo`, `--umbral` (cm), `--buzzer`, `--intervalo`, `--lecturas`.

### Probarlo sin hardware
```bash
python main.py --simulate --lecturas 10 --intervalo 0.1
```

## Salida de ejemplo
```
Distancia:   82.4 cm
Distancia:   14.9 cm   ⚠️  objeto cerca
```
