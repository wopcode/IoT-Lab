"""Riego automático: enciende una bomba (por relé) cuando la tierra está seca.

Uso:
    python main.py                          # revisa la tierra cada 10 s
    python main.py --riego-seg 8 --espera 1800
    python main.py --simulate --ciclos 12 --intervalo 0.2 --riego-seg 1 --espera 2

Seguridad: la bomba nunca funciona más de --riego-seg segundos seguidos y siempre se
respeta un tiempo de espera entre riegos, para no inundar la maceta.
"""
import argparse
import random
import time


def segundos_validos(valor):
    n = float(valor)
    if not 0 < n <= 120:
        raise argparse.ArgumentTypeError("--riego-seg debe estar entre 0 y 120 segundos")
    return n


def leer_args():
    p = argparse.ArgumentParser(description="Riego automático")
    p.add_argument("--sensor", type=int, default=17, help="GPIO de la salida digital (DO) del sensor de humedad")
    p.add_argument("--rele", type=int, default=27, help="GPIO que activa el relé de la bomba")
    p.add_argument("--seco-en", choices=["alto", "bajo"], default="alto",
                   help="nivel que entrega el sensor cuando la tierra está seca (por defecto alto)")
    p.add_argument("--rele-activo-alto", action="store_true",
                   help="el relé se activa con nivel alto (por defecto se activa con nivel bajo)")
    p.add_argument("--riego-seg", type=segundos_validos, default=5, help="duración de cada riego (máx. 120 s)")
    p.add_argument("--espera", type=float, default=1800, help="segundos mínimos entre riegos (por defecto 1800)")
    p.add_argument("--intervalo", type=float, default=10, help="segundos entre revisiones")
    p.add_argument("--ciclos", type=int, default=0, help="número de revisiones (0 = infinito)")
    p.add_argument("--simulate", action="store_true", help="simula sensor y bomba")
    return p.parse_args()


class Simulacion:
    """Tierra que se va secando sola y se moja cuando se riega."""

    def __init__(self):
        self.humedad = 40.0  # 0 = seca, 100 = empapada

    def esta_seca(self):
        self.humedad -= random.uniform(3, 9)
        return self.humedad < 25

    def regar(self):
        self.humedad = 70.0


def crear_dispositivos(args):
    """Devuelve (esta_seca, bomba_on, bomba_off)."""
    if args.simulate:
        sim = Simulacion()

        def bomba_on():
            sim.regar()

        return sim.esta_seca, bomba_on, lambda: None

    from gpiozero import DigitalInputDevice, OutputDevice  # pip install gpiozero

    sensor = DigitalInputDevice(args.sensor)
    bomba = OutputDevice(args.rele, active_high=args.rele_activo_alto, initial_value=False)
    seco_alto = args.seco_en == "alto"
    return (lambda: bool(sensor.value) == seco_alto), bomba.on, bomba.off


def main():
    args = leer_args()
    esta_seca, bomba_on, bomba_off = crear_dispositivos(args)
    ultimo_riego = None
    n = 0
    try:
        while args.ciclos == 0 or n < args.ciclos:
            n += 1
            ahora = time.monotonic()
            en_espera = ultimo_riego is not None and ahora - ultimo_riego < args.espera
            if not esta_seca():
                print("🌱 Tierra húmeda")
            elif en_espera:
                faltan = args.espera - (ahora - ultimo_riego)
                print(f"⏳ Tierra seca, pero el último riego fue hace poco (faltan {faltan:.0f} s)")
            else:
                print(f"💧 Tierra seca: regando {args.riego_seg:g} s")
                bomba_on()
                time.sleep(args.riego_seg)
                bomba_off()
                ultimo_riego = time.monotonic()
            time.sleep(args.intervalo)
    finally:
        bomba_off()  # pase lo que pase, la bomba queda apagada


if __name__ == "__main__":
    try:
        main()
    except ImportError as e:
        raise SystemExit(
            f"Falta instalar '{e.name}'. Ejecuta: pip install -r requirements.txt "
            "(o prueba con --simulate)."
        )
    except KeyboardInterrupt:
        print("\nTerminado. Bomba apagada.")
