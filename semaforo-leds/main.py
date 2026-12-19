"""Semáforo con 3 LEDs controlado desde la Raspberry Pi.

Uso:
    python main.py                       # ciclo infinito (Ctrl+C para salir)
    python main.py --cycles 3            # tres ciclos y termina
    python main.py --simulate            # sin hardware: muestra el semáforo en pantalla
"""
import argparse
import time


def leer_args():
    p = argparse.ArgumentParser(description="Semáforo con LEDs")
    p.add_argument("--rojo-pin", type=int, default=17, help="GPIO del LED rojo (por defecto 17)")
    p.add_argument("--amarillo-pin", type=int, default=27, help="GPIO del LED amarillo (por defecto 27)")
    p.add_argument("--verde-pin", type=int, default=22, help="GPIO del LED verde (por defecto 22)")
    p.add_argument("--t-rojo", type=float, default=5, help="segundos en rojo")
    p.add_argument("--t-verde", type=float, default=5, help="segundos en verde")
    p.add_argument("--t-amarillo", type=float, default=2, help="segundos en amarillo")
    p.add_argument("--cycles", type=int, default=0, help="número de ciclos (0 = infinito)")
    p.add_argument("--simulate", action="store_true", help="simula los LEDs en pantalla")
    return p.parse_args()


class LedSimulado:
    """Imita un LED de gpiozero: solo imprime cuando cambia."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.encendido = False

    def on(self):
        self.encendido = True

    def off(self):
        self.encendido = False


def crear_leds(args):
    if args.simulate:
        return {n: LedSimulado(n) for n in ("rojo", "amarillo", "verde")}
    from gpiozero import LED  # pip install gpiozero

    return {
        "rojo": LED(args.rojo_pin),
        "amarillo": LED(args.amarillo_pin),
        "verde": LED(args.verde_pin),
    }


def mostrar(leds, activo):
    for nombre, led in leds.items():
        led.on() if nombre == activo else led.off()
    iconos = {"rojo": "🔴", "amarillo": "🟡", "verde": "🟢"}
    print(f"{iconos[activo]} {activo}")


def main():
    args = leer_args()
    leds = crear_leds(args)
    fases = [("rojo", args.t_rojo), ("verde", args.t_verde), ("amarillo", args.t_amarillo)]
    ciclo = 0
    try:
        while args.cycles == 0 or ciclo < args.cycles:
            for color, segundos in fases:
                mostrar(leds, color)
                time.sleep(segundos)
            ciclo += 1
    finally:
        for led in leds.values():
            led.off()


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
