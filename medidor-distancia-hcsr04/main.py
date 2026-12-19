"""Medidor de distancia con el sensor ultrasónico HC-SR04 y alerta de cercanía.

Uso:
    python main.py                       # mide cada 0.5 s
    python main.py --umbral 15 --buzzer 18
    python main.py --simulate --lecturas 10
"""
import argparse
import random
import time


def leer_args():
    p = argparse.ArgumentParser(description="Medidor de distancia HC-SR04")
    p.add_argument("--trig", type=int, default=23, help="GPIO del pin TRIG (por defecto 23)")
    p.add_argument("--echo", type=int, default=24, help="GPIO del pin ECHO (por defecto 24)")
    p.add_argument("--umbral", type=float, default=20, help="alerta si hay algo a menos de N cm")
    p.add_argument("--buzzer", type=int, default=None, help="GPIO de un zumbador (opcional)")
    p.add_argument("--intervalo", type=float, default=0.5, help="segundos entre lecturas")
    p.add_argument("--lecturas", type=int, default=0, help="número de lecturas (0 = infinito)")
    p.add_argument("--simulate", action="store_true", help="usa distancias simuladas")
    return p.parse_args()


def crear_medidor(args):
    """Devuelve una función que entrega la distancia en centímetros."""
    if args.simulate:
        estado = {"d": 80.0}

        def simulado():
            estado["d"] = min(200, max(3, estado["d"] + random.uniform(-25, 25)))
            return estado["d"]

        return simulado

    from gpiozero import DistanceSensor  # pip install gpiozero

    sensor = DistanceSensor(echo=args.echo, trigger=args.trig, max_distance=2)
    return lambda: sensor.distance * 100  # gpiozero entrega metros


def main():
    args = leer_args()
    medir = crear_medidor(args)
    buzzer = None
    if args.buzzer is not None and not args.simulate:
        from gpiozero import Buzzer

        buzzer = Buzzer(args.buzzer)

    n = 0
    while args.lecturas == 0 or n < args.lecturas:
        cm = medir()
        cerca = cm < args.umbral
        print(f"Distancia: {cm:6.1f} cm" + ("   ⚠️  objeto cerca" if cerca else ""))
        if buzzer:
            buzzer.on() if cerca else buzzer.off()
        n += 1
        time.sleep(args.intervalo)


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
