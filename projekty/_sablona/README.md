# Název projektu

Co projekt dělá, jednou nebo dvěma větami.

> Hodnoty níže jsou příklad (tlačítko a LED), přepiš je.

## Součástky

- 1× Freaduino UNO
- 1× modul s tlačítkem
- 1× modul s 5 mm LED

Vše ze [seznamu součástek](../../SOUCASTKY.md).

## Zapojení

| Modul | Vývod modulu | Pin na desce |
|---|---|---|
| Tlačítko | signál | A0 |
| Tlačítko | napájení | 5V |
| Tlačítko | zem | GND |
| LED | signál | D5 |
| LED | napájení | 5V |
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

Jak kód nahrát a co má deska dělat.

## Poznámky

