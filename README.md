# Arduino

Moje projekty pro Arduino, včetně schémat zapojení. Na desce běží firmware v Rustu, aplikace v počítači jsou v Pythonu nebo JavaScriptu.

- [SOUCASTKY.md](SOUCASTKY.md): co mám doma k dispozici
- [docs/instalace.md](docs/instalace.md): instalace nástrojů a příprava desky
- [docs/jazyky.md](docs/jazyky.md): co v čem píšu a jak spolu deska a počítač komunikují
- [projekty/](projekty/): jednotlivé projekty, každý ve vlastní složce

## Projekty

| Projekt | Popis | Aplikace v počítači |
|---|---|---|
| [01 – Tlačítko a LED](projekty/01-tlacitko-led/README.md) | LED se přepíná tlačítkem i z počítače | Python, JavaScript |

## Nový projekt

1. Zkopíruj šablonu: `cp -R projekty/_sablona projekty/01-nazev-projektu`
2. V jeho `README.md` vyplň součástky, tabulku zapojení a schéma.
3. Firmware dej do `firmware/`, případnou aplikaci do `python/` nebo `javascript/`, a přidej řádek do tabulky výše.

Schémata se píší v [Mermaidu](https://mermaid.js.org/) přímo do `README.md`, takže je GitHub zobrazí a změny jsou vidět v diffu. Fotky nebo exporty z Fritzingu či KiCadu patří do složky projektu.
