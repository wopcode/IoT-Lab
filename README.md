# 🔌 IoT Lab

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-C51A4A?logo=raspberrypi&logoColor=white)
![MQTT](https://img.shields.io/badge/MQTT-660066?logo=mqtt&logoColor=white)
![Licencia MIT](https://img.shields.io/badge/Licencia-MIT-22C55E)
![PRs bienvenidos](https://img.shields.io/badge/PRs-bienvenidos-38BDF8)

Colección de proyectos de **Internet de las Cosas (IoT)** con Raspberry Pi y Python: sensores,
actuadores y envío de datos a la nube. Cada proyecto vive en su carpeta, con su propio script,
su README (materiales, conexión de pines y cómo ejecutarlo) y sus dependencias.

## 📚 Proyectos

| Proyecto | Qué hace | Hardware | Nivel |
|---|---|---|---|
| [🌡️ termometro-dht11](termometro-dht11) | Lee temperatura y humedad y las envía a Beebotte | DHT11 | Principiante |
| [🚦 semaforo-leds](semaforo-leds) | Semáforo de 3 LEDs en ciclo | 3 LEDs | Principiante |
| [🚶 sensor-movimiento-pir](sensor-movimiento-pir) | Detecta movimiento y lo guarda en un CSV | Sensor PIR | Principiante |
| [📏 medidor-distancia-hcsr04](medidor-distancia-hcsr04) | Mide distancia y avisa si algo está cerca | HC-SR04 | Intermedio |
| [🌱 riego-automatico](riego-automatico) | Riega una planta cuando la tierra está seca | Sensor de humedad + relé | Intermedio |
| [📡 monitor-cpu-mqtt](monitor-cpu-mqtt) | Publica la temperatura y carga de la CPU por MQTT | Ninguno | Intermedio |

## 🧰 Qué necesitas

- Una **Raspberry Pi** con Raspberry Pi OS (los scripts usan pines GPIO).
- **Python 3.9 o superior**.
- Los materiales de cada proyecto, que se listan en su README.

## 🚀 Cómo usar un proyecto

```bash
cd semaforo-leds
pip install -r requirements.txt
python main.py
```

Cada script acepta `--help` para ver sus opciones.

## 🧪 Probar sin hardware

Todos los scripts incluyen un **modo simulación** que no necesita sensores, pines GPIO ni internet,
para que puedas ver cómo funcionan desde cualquier computador:

```bash
python main.py --simulate
```

> Los scripts se probaron en modo simulación. Antes de conectar algo a la corriente, como una
> bomba de agua, revisa dos veces la conexión de pines del README del proyecto.

## 🔐 Claves y datos privados

Nunca escribas claves dentro del código. Los proyectos que usan servicios en la nube las leen de
**variables de entorno** (ver el `.env.example` de cada carpeta). El archivo `.env` está en el
`.gitignore` y no se sube al repositorio.

## ➕ Agregar un proyecto nuevo

1. Crea una carpeta con el nombre del proyecto en minúsculas y con guiones.
2. Dentro pon `main.py`, `requirements.txt` y un `README.md` con materiales, conexión y ejecución.
3. Añade un modo `--simulate` para poder probarlo sin hardware.
4. Agrégalo a la tabla de este README.

## 🤝 Contribuir

¿Tienes un proyecto IoT para sumar? Lee la [guía para contribuir](CONTRIBUTING.md). Los issues y pull requests son bienvenidos.

## 📄 Licencia

[MIT](LICENSE) © 2026 Eddy Moya
