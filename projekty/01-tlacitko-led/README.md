# 01 – Tlačítko a LED

Každý stisk tlačítka přepne LED. Stejný projekt v Rustu, Pythonu a JavaScriptu.

**Stav:** Python a JavaScript vyzkoušené na simulované desce, Rust zatím nepřeložený. Na skutečné desce nic z toho neběželo.

## Součástky

- 1× Freaduino UNO
- 1× modul s tlačítkem
- 1× modul s 5 mm LED

Vše ze [seznamu součástek](../../SOUCASTKY.md).

## Zapojení

Zapojuj s odpojeným USB kabelem a řiď se popisky na modulech.

| Modul | Vývod modulu | Pin na desce |
|---|---|---|
| Tlačítko | signál | A0 |
| Tlačítko | napájení | 5V |
| Tlačítko | zem | GND |
| LED | signál | D5 |
| LED | napájení (pokud ho modul má) | 5V |
| LED | zem | GND |

```mermaid
flowchart LR
    BTN["Modul s tlačítkem"]
    UNO["Freaduino UNO"]
    LED["Modul s LED"]
    BTN -- "signál → A0" --> UNO
    UNO -- "D5 → signál" --> LED
    UNO -. "5V, GND" .-> BTN
    UNO -. "5V, GND" .-> LED
```

## Spuštění

Nejdřív projdi [instalaci a přípravu desky](../../docs/instalace.md).

**Rust** (program se nahraje do desky a běží samostatně):

```bash
cd rust && cargo run
```

**Python** (deska s Firmatou musí zůstat připojená):

```bash
cd python && uv run main.py
```

**JavaScript** (deska s Firmatou musí zůstat připojená):

```bash
cd javascript && npm install && npm start
```

Python a JavaScript si port najdou samy. Když vyberou špatný, zadej ho: `uv run main.py /dev/cu.usbserial-XXXX` nebo `npm start -- /dev/cu.usbserial-XXXX`.
