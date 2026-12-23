# Jazyky

| Část | Jazyk | Kde běží |
|---|---|---|
| **Firmware** | Rust (avr-hal) | na desce |
| **Aplikace** | Python (pyserial) nebo JavaScript (Node.js, serialport) | v počítači |

Rust čte senzory a řídí výstupy. Aplikace posílá příkazy a zpracovává nebo zobrazuje data. Python se hodí na měření, grafy a zpracování dat, JavaScript na propojení s webem. Projekt nemusí mít aplikaci žádnou, firmware funguje i samostatně.

## Komunikace

Firmware a aplikace si přes USB (sériová linka, 57600 baudů) posílají krátké textové zprávy. Každý projekt má svoje zprávy popsané v `README.md`. Společná pravidla:

- Deska posílá řádky zakončené `\n`, například `LED 1`.
- Po startu deska sama ohlásí stav, aby aplikace poznala, že je připravená. Otevření portu desku obvykle restartuje.
- Příkaz pro desku je jeden znak, například `t`. Na `?` deska odpoví aktuálním stavem.
- Port může mít otevřený jen jeden program. Před nahráním firmwaru aplikaci ukonči.

## Další možnosti

Kdyby Rust nevyhovoval, na desce (předpokládá se čip ATmega328P, 32 KB flash a 2 KB RAM) může běžet i:

- **C++ (Arduino):** nejvíc návodů a knihoven, používá ho i manuál ke kitu.
- **C bez Arduino knihoven:** pro pochopení registrů a časovačů.
- **Go (TinyGo):** jen malé projekty, 2 KB RAM rychle dojdou.

MicroPython a CircuitPython se do 2 KB RAM nevejdou, potřebují třeba Raspberry Pi Pico nebo ESP32.
