# Dostupné součástky

Když něco přibude, přidej řádek. Když se něco rozbije nebo je to natrvalo zabudované, uprav počet.

## Arduino Starter Kit (ElecFreaks, EF32)

Zdroj: [stránka produktu](https://www.hwkitchen.cz/arduino-starter-kit-pro-zacatecniky/) a [manuál (PDF)](https://www.hwkitchen.cz/user/related_files/arduino-starter-kit-pro-zacatecniky-navod-priklady.pdf). Signály a piny pocházejí z ukázkových kódů v manuálu.

### Deska a příslušenství

| Ks | Součástka | Poznámka |
|---:|---|---|
| 1 | Freaduino UNO | Kompatibilní s Arduino UNO, napájení 5 V až 2 A, přepínač 3,3 V / 5 V (před zapojením zkontroluj polohu) |
| 1 | Mini USB kabel | |
| 30 | Propojky | |
| 1 | Krabička | |

### Vstupy (senzory a ovládání)

| Ks | Součástka | Signál | Pin v manuálu | Poznámka |
|---:|---|---|---|---|
| 1 | Modul s tlačítkem | digitální | A0 | `INPUT_PULLUP`, stisk = `LOW` |
| 1 | Modul s fotorezistorem | analogový | A0 | |
| 1 | Modul se senzorem vibrací | digitální | A0 | `INPUT_PULLUP`, otřes = `HIGH` |
| 1 | PIR modul (pohyb) | digitální | A0 | pohyb = `HIGH` |
| 1 | Modul se senzorem půdní vlhkosti | analogový | A0 | |
| 1 | Modul s rotačním enkodérem | digitální, 2 kanály | A: D2, B: A0 | kanál A přes přerušení |
| 1 | Modul teploty a vlhkosti | digitální, jednovodičový | A0 | DHT11 |
| 1 | Infračervený senzor | digitální | A0 | IR přijímač, v manuálu knihovna IRremote (starší verze) |

### Výstupy

| Ks | Součástka | Signál | Pin v manuálu | Poznámka |
|---:|---|---|---|---|
| 1 | Modul s 5 mm LED | digitální / PWM | D5 | |
| 1 | Buzzer modul | PWM | D6 | pasivní |
| 1 | Relé modul | digitální | D6 | sepnuto = `HIGH` |
| 1 | Mini servomotor | servo | D6 | knihovna Servo |
| 1 | Mini motor | digitální / PWM | D6 | |
| 1 | Mini větráček | | | v manuálu se používá společně s motorem |
| 1 | Modul se sedmisegmentovým displejem | CLK + DIO | CLK: D4, DIO: D5 | řadič TM1637, podle kódu 4 číslice |

### Ověřit v krabičce

- [ ] IR dálkový ovladač: popis produktu i manuál ho zmiňují, seznam obsahu ne
- [ ] Barva LED
- [ ] Označení hlavního čipu na desce (u UNO se čeká ATmega328P)
- [ ] Motor: je to modul s budičem, nebo holý motorek? Holý motorek se nesmí připojit přímo na pin, potřebuje tranzistor a diodu.

## Ostatní

| Ks | Součástka | Poznámka |
|---:|---|---|
| | | |
