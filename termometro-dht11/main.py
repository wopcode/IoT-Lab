"""Termómetro con DHT11: lee temperatura y humedad y las envía a Beebotte.

Uso:
    python main.py                 # lee el sensor y envía a Beebotte cada 5 min
    python main.py --simulate      # sin hardware ni internet (valores inventados)
    python main.py --once          # una sola lectura y termina

Las claves de Beebotte van en variables de entorno, nunca en el código:
    BEEBOTTE_ACCESS_KEY y BEEBOTTE_SECRET_KEY
"""
import argparse
import os
import random
import time


def leer_args():
    p = argparse.ArgumentParser(description="Termómetro DHT11 -> Beebotte")
    p.add_argument("--pin", type=int, default=11, help="pin GPIO (BCM) del sensor (por defecto 11)")
    p.add_argument("--period", type=int, default=300, help="segundos entre lecturas (por defecto 300)")
    p.add_argument("--canal", default="IoT_House", help="canal de Beebotte (por defecto IoT_House)")
    p.add_argument("--once", action="store_true", help="hace una sola lectura y termina")
    p.add_argument("--simulate", action="store_true", help="usa datos simulados, sin sensor ni envío")
    return p.parse_args()


def crear_lector(args):
    """Devuelve una función que entrega (humedad, temperatura)."""
    if args.simulate:
        estado = {"t": 24.0, "h": 55.0}

        def simulado():
            estado["t"] += random.uniform(-0.4, 0.4)
            estado["h"] = min(90, max(20, estado["h"] + random.uniform(-1.5, 1.5)))
            return estado["h"], estado["t"]

        return simulado

    import Adafruit_DHT  # pip install Adafruit_DHT (solo en la Raspberry Pi)

    return lambda: Adafruit_DHT.read_retry(Adafruit_DHT.DHT11, args.pin)


def crear_recursos(args):
    """Devuelve (temperatura, humedad) como recursos de Beebotte, o (None, None) en simulación."""
    if args.simulate:
        return None, None

    from beebotte import BBT, Resource  # pip install beebotte

    acceso = os.environ.get("BEEBOTTE_ACCESS_KEY")
    secreta = os.environ.get("BEEBOTTE_SECRET_KEY")
    if not acceso or not secreta:
        raise SystemExit("Faltan BEEBOTTE_ACCESS_KEY y BEEBOTTE_SECRET_KEY (ver .env.example).")
    bbt = BBT(acceso, secreta)
    return Resource(bbt, args.canal, "temperature"), Resource(bbt, args.canal, "humidity")


def main():
    args = leer_args()
    leer = crear_lector(args)
    temp_res, humid_res = crear_recursos(args)

    while True:
        humedad, temperatura = leer()
        if humedad is None or temperatura is None:
            print("Falla al leer el sensor DHT11")
        else:
            print(f"Temp={temperatura:.1f}°C  Humedad={humedad:.1f}%")
            if temp_res is None:
                print("  (simulación: no se envía a Beebotte)")
            else:
                try:
                    temp_res.write(temperatura)
                    humid_res.write(humedad)
                except Exception:
                    print("Error de conexión con Beebotte")
        if args.once:
            break
        time.sleep(args.period)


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
