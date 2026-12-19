"""Publica por MQTT la temperatura y la carga del procesador (Raspberry Pi u otro Linux).

Uso:
    python main.py --broker 192.168.1.50          # publica cada 10 s en ese broker
    python main.py --dry-run --count 3            # muestra el mensaje sin conectarse a nada
    python main.py --simulate --dry-run --count 3 # con valores inventados (útil fuera de Linux)

Si el broker pide usuario y clave, usa MQTT_USER y MQTT_PASSWORD (variables de entorno).
"""
import argparse
import json
import os
import random
import socket
import time
from datetime import datetime, timezone

RUTA_TEMP = "/sys/class/thermal/thermal_zone0/temp"


def leer_args():
    p = argparse.ArgumentParser(description="Monitor del procesador por MQTT")
    p.add_argument("--broker", default="localhost", help="dirección del broker MQTT (por defecto localhost)")
    p.add_argument("--port", type=int, default=1883, help="puerto del broker (por defecto 1883)")
    p.add_argument("--topic", default="iotlab", help="prefijo del tópico (por defecto iotlab)")
    p.add_argument("--intervalo", type=float, default=10, help="segundos entre mensajes")
    p.add_argument("--count", type=int, default=0, help="número de mensajes (0 = infinito)")
    p.add_argument("--dry-run", action="store_true", help="solo imprime, no se conecta al broker")
    p.add_argument("--simulate", action="store_true", help="usa valores inventados")
    return p.parse_args()


def temperatura_cpu():
    try:
        with open(RUTA_TEMP) as f:
            return round(int(f.read().strip()) / 1000, 1)
    except (OSError, ValueError):
        return None  # no es una placa con ese sensor


def carga_cpu():
    return round(os.getloadavg()[0], 2) if hasattr(os, "getloadavg") else None


def medir(args):
    if args.simulate:
        return round(random.uniform(42, 68), 1), round(random.uniform(0.05, 1.5), 2)
    return temperatura_cpu(), carga_cpu()


def conectar(args):
    import paho.mqtt.client as mqtt  # pip install paho-mqtt

    cliente = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    usuario = os.environ.get("MQTT_USER")
    if usuario:
        cliente.username_pw_set(usuario, os.environ.get("MQTT_PASSWORD", ""))
    cliente.connect(args.broker, args.port, keepalive=60)
    cliente.loop_start()
    return cliente


def main():
    args = leer_args()
    host = socket.gethostname()
    topico = f"{args.topic}/{host}/estado"
    cliente = None if args.dry_run else conectar(args)

    n = 0
    while args.count == 0 or n < args.count:
        temp, carga = medir(args)
        mensaje = json.dumps({
            "host": host,
            "hora_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "cpu_temp_c": temp,
            "carga_1min": carga,
        }, ensure_ascii=False)
        if cliente is None:
            print(f"[dry-run] {topico} -> {mensaje}")
        else:
            cliente.publish(topico, mensaje)
            print(f"Publicado en {topico}: {mensaje}")
        n += 1
        time.sleep(args.intervalo)

    if cliente is not None:
        cliente.loop_stop()
        cliente.disconnect()


if __name__ == "__main__":
    try:
        main()
    except ImportError as e:
        raise SystemExit(
            f"Falta instalar '{e.name}'. Ejecuta: pip install -r requirements.txt "
            "(o prueba con --simulate)."
        )
    except KeyboardInterrupt:
        print("\nTerminado.")
