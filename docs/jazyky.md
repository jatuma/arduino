# V čem programovat Arduino

Platí pro desku kompatibilní s UNO: předpokládá se čip ATmega328P, tedy 32 KB flash a 2 KB RAM.

## Program běží přímo na desce

| Jazyk | Nástroje | Obtížnost | Podpora modulů z kitu | Kdy zvolit |
|---|---|---|---|---|
| **C++ (Arduino)** | Arduino IDE, nebo VS Code + PlatformIO | nízká | plná, manuál i většina návodů | výchozí volba |
| **C bez Arduino knihoven** | avr-gcc + avr-libc | vysoká | ovladače si píšeš sám | chceš pochopit registry a časovače |
| **Rust** | avr-hal, nightly toolchain | vysoká | částečná, komunitní knihovny | Rust už znáš nebo se ho chceš učit |
| **Go (TinyGo)** | TinyGo | střední | částečná, 2 KB RAM rychle dojdou | znáš Go a stačí ti malé projekty |
| **Bloky** | mBlock | velmi nízká | základní moduly | první kroky, děti |

## Program běží v počítači

Na desce je nahraný firmware Firmata a počítač ji ovládá přes USB. Deska proto nefunguje samostatně a moduly citlivé na časování (DHT11, IR přijímač) standardní Firmata nepodporuje.

| Jazyk | Nástroje | Kdy zvolit |
|---|---|---|
| **Python** | pyFirmata2 | propojení s počítačem, grafy, zpracování dat |
| **JavaScript** | Node.js + Johnny-Five | propojení s webem |

## Co na UNO nejde

**MicroPython a CircuitPython** se do 2 KB RAM nevejdou. Pro Python přímo na čipu je potřeba jiná deska, například Raspberry Pi Pico nebo ESP32.

## Co používám

**Rust, Python a JavaScript.** Podle projektu:

- **Rust**, když má deska fungovat samostatně, nebo když projekt používá DHT11 či IR přijímač.
- **Python**, když jde o měření, grafy a zpracování dat v počítači.
- **JavaScript**, když jde o propojení s webem.

Instalace a příprava desky: [instalace.md](instalace.md).
