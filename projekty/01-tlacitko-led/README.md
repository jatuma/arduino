# 01 – Tlačítko a LED

LED se přepíná tlačítkem i z počítače a aplikace ukazuje její aktuální stav. Tlačítko funguje i bez připojené aplikace.

**Stav:** aplikace vyzkoušené proti simulované desce, kód firmwaru se přeloží, výsledný soubor pro desku ale zatím nevznikl (chybí `avr-gcc`). Na skutečné desce nic z toho neběželo.

| Složka | Co to je | Kde běží |
|---|---|---|
| `firmware/` | program v Rustu | na desce |
| `python/` | aplikace v terminálu | v počítači |
| `javascript/` | stejná aplikace v Node.js | v počítači |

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

## Komunikace

Sériová linka přes USB, 57600 baudů.

| Směr | Zpráva | Význam |
|---|---|---|
| počítač → deska | `1` / `0` | zapnout / vypnout LED |
| počítač → deska | `t` | přepnout LED |
| počítač → deska | `?` | pošli stav |
| deska → počítač | `LED 1` / `LED 0` | LED svítí / nesvítí |

Deska posílá stav po startu, po každém příkazu a po stisku tlačítka. Další příkaz posílej až po její odpovědi.

## Spuštění

Nejdřív projdi [instalaci a přípravu desky](../../docs/instalace.md).

1. Nahraj firmware do desky:

   ```bash
   cd firmware && cargo run
   ```

2. Spusť jednu z aplikací. Port může mít otevřený jen jedna.

   ```bash
   cd python && uv run main.py
   ```
   ```bash
   cd javascript && npm install && npm start
   ```

Aplikace si port najdou samy. Když vyberou špatný, zadej ho: `uv run main.py /dev/cu.usbserial-XXXX` nebo `npm start -- /dev/cu.usbserial-XXXX`.
