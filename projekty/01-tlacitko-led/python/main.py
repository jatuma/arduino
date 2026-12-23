"""Tlačítko přepíná LED. Na desce musí být nahraná StandardFirmata."""

import sys
import time

from pyfirmata2 import BOARDS, Board
from serial.tools import list_ports

LED_PIN = 5
BUTTON_PIN = 14  # A0 má v digitálním číslování UNO číslo 14
DEBOUNCE_S = 0.02

# Výchozí rozložení knihovny nemá A0-A5 jako digitální piny 14-19
# a automatické načtení pinů s aktuální StandardFirmata selže.
UNO = BOARDS["arduino"] | {"digital": tuple(range(20))}


class Toggle:
    def __init__(self, led):
        self.led = led
        self.lit = False
        self.pressed = False
        self.changed_at = 0.0

    def on_button(self, value):
        # S pull-up odporem je stisknuté tlačítko LOW.
        pressed = not value
        if pressed == self.pressed:
            return
        now = time.monotonic()
        bounce = now - self.changed_at < DEBOUNCE_S
        self.pressed = pressed
        self.changed_at = now
        if pressed and not bounce:
            self.lit = not self.lit
            self.led.write(int(self.lit))
            print("LED svítí" if self.lit else "LED nesvítí", flush=True)


def find_port():
    return next((p.device for p in list_ports.comports() if p.vid), None)


def main():
    # Port se najde sám, případně: uv run main.py /dev/cu.usbserial-XXXX
    port = sys.argv[1] if len(sys.argv) > 1 else find_port()
    if port is None:
        sys.exit("Deska nenalezena. Zkontroluj USB kabel nebo zadej port.")
    board = Board(port, layout=UNO)
    if board.firmata_version is None:
        print("Deska se neozvala, je na ní nahraná StandardFirmata?")
    led = board.get_pin(f"d:{LED_PIN}:o")
    led.write(0)
    button = board.get_pin(f"d:{BUTTON_PIN}:u")
    button.register_callback(Toggle(led).on_button)
    board.samplingOn()
    print("Připraveno, stiskni tlačítko. Konec: Ctrl+C", flush=True)
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        led.write(0)
        board.exit()


if __name__ == "__main__":
    main()
