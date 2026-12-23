"""Ovládá LED na desce a ukazuje její stav. Na desce běží firmware z ../firmware."""

import os
import sys
import threading

import serial
from serial.tools import list_ports

BAUD = 57600
COMMANDS = {"1", "0", "t"}


def find_port():
    return next((p.device for p in list_ports.comports() if p.vid), None)


def wait_for_board(board):
    """Deska se po otevření portu restartuje a sama ohlásí stav."""
    board.timeout = 3
    if line := board.readline():
        return line
    # Některé desky se nerestartují, těm je potřeba o stav říct.
    board.write(b"?")
    return board.readline()


def show(line):
    match line.decode("ascii", errors="replace").split():
        case ["LED", "1"]:
            print("LED svítí", flush=True)
        case ["LED", "0"]:
            print("LED nesvítí", flush=True)


def show_changes(board, closing):
    board.timeout = None
    try:
        while True:
            show(board.readline())
    except (serial.SerialException, OSError, TypeError):
        if not closing.is_set():
            print("Spojení s deskou se přerušilo.", file=sys.stderr, flush=True)
            # Hlavní vlákno čeká na klávesnici, sys.exit() by ho neukončil.
            os._exit(1)


def main():
    # Port se najde sám, případně: uv run main.py /dev/cu.usbserial-XXXX
    port = sys.argv[1] if len(sys.argv) > 1 else find_port()
    if port is None:
        sys.exit("Deska nenalezena. Zkontroluj USB kabel nebo zadej port.")

    closing = threading.Event()
    with serial.Serial(port, BAUD) as board:
        line = wait_for_board(board)
        if not line:
            sys.exit("Deska neodpovídá, je na ní nahraný firmware?")
        print("Připojeno. 1 = zapnout, 0 = vypnout, t = přepnout, q = konec")
        show(line)
        threading.Thread(
            target=show_changes, args=(board, closing), daemon=True
        ).start()
        try:
            for command in map(str.strip, sys.stdin):
                if command == "q":
                    break
                if command in COMMANDS:
                    board.write(command.encode())
        except KeyboardInterrupt:
            pass
        closing.set()


if __name__ == "__main__":
    main()
