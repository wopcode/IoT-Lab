"""Detector de movimiento con sensor PIR: guarda cada detección en un CSV.

Uso:
    python main.py                          # escucha el sensor indefinidamente
    python main.py --buzzer 18              # además hace sonar un zumbador
    python main.py --simulate --duracion 10 # sin hardware, durante 10 segundos
"""
import argparse
import csv
import random
import time
from datetime import datetime
from pathlib import Path


def leer_args():
    p = argparse.ArgumentParser(description="Detector de movimiento PIR")
    p.add_argument("--pin", type=int, default=4, help="GPIO del sensor PIR (por defecto 4)")
    p.add_argument("--buzzer", type=int, default=None, help="GPIO de un zumbador (opcional)")
    p.add_argument("--archivo", default="movimientos.csv", help="CSV donde se guardan los eventos")
    p.add_argument("--duracion", type=float, default=0, help="segundos a escuchar (0 = infinito)")
    p.add_argument("--simulate", action="store_true", help="genera movimientos simulados")
    return p.parse_args()


def registrar(ruta, evento):
    """Añade una fila al CSV (crea el archivo con encabezado si no existe)."""
    nuevo = not Path(ruta).exists()
    with open(ruta, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nuevo:
            w.writerow(["fecha_hora", "evento"])
        w.writerow([datetime.now().isoformat(timespec="seconds"), evento])


def main():
    args = leer_args()
    buzzer = None

    def al_detectar():
        registrar(args.archivo, "movimiento")
        print(f"{datetime.now():%H:%M:%S}  🚶 Movimiento detectado")
        if buzzer:
            buzzer.beep(on_time=0.2, off_time=0.1, n=2, background=True)

    if not args.simulate:
        from gpiozero import Buzzer, MotionSensor  # pip install gpiozero

        pir = MotionSensor(args.pin)
        buzzer = Buzzer(args.buzzer) if args.buzzer is not None else None
        pir.when_motion = al_detectar
        print(f"Escuchando el sensor PIR en GPIO {args.pin}... (Ctrl+C para salir)")
    else:
        print("Modo simulación: se generan movimientos al azar.")

    inicio = time.monotonic()
    while args.duracion == 0 or time.monotonic() - inicio < args.duracion:
        if args.simulate and random.random() < 0.35:
            al_detectar()
        time.sleep(0.5)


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
