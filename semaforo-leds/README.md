# 🚦 Semáforo con LEDs

Un semáforo de 3 LEDs (rojo, verde y amarillo) que cambia de luz en un ciclo. Es el primer
proyecto ideal para aprender a controlar pines GPIO.

**Nivel:** principiante · **Placa:** Raspberry Pi

## Materiales
- Raspberry Pi
- 3 LEDs (rojo, amarillo, verde)
- 3 resistencias de 220 Ω
- Protoboard y cables Dupont

## Conexión
Cada LED va con su resistencia en serie, del pin GPIO al ánodo (pata larga), y el cátodo a GND.

| LED | GPIO |
|---|---|
| Rojo | 17 (pin 11) |
| Amarillo | 27 (pin 13) |
| Verde | 22 (pin 15) |
| Cátodos | GND (pin 9) |

## Cómo ejecutarlo
```bash
pip install -r requirements.txt
python main.py
```

Opciones: `--t-rojo`, `--t-verde`, `--t-amarillo` (segundos), `--cycles`, y los pines con `--rojo-pin`, `--amarillo-pin`, `--verde-pin`.

### Probarlo sin hardware
```bash
python main.py --simulate --cycles 1 --t-rojo 1 --t-verde 1 --t-amarillo 1
```

## Salida de ejemplo
```
🔴 rojo
🟢 verde
🟡 amarillo
```
