# Arduino

Moje projekty pro Arduino, včetně schémat zapojení.

- [SOUCASTKY.md](SOUCASTKY.md): co mám doma k dispozici
- [docs/instalace.md](docs/instalace.md): instalace nástrojů a příprava desky
- [docs/jazyky.md](docs/jazyky.md): Rust, Python, JavaScript a další možnosti
- [projekty/](projekty/): jednotlivé projekty, každý ve vlastní složce

## Projekty

| Projekt | Popis | Jazyky |
|---|---|---|
| [01 – Tlačítko a LED](projekty/01-tlacitko-led/README.md) | Stisk tlačítka přepne LED | Rust, Python, JavaScript |

## Nový projekt

1. Zkopíruj šablonu: `cp -R projekty/_sablona projekty/01-nazev-projektu`
2. V jeho `README.md` vyplň součástky, tabulku zapojení a schéma.
3. Přidej kód do podsložky podle jazyka (`rust/`, `python/`, `javascript/`) a řádek do tabulky výše.

Schémata se píší v [Mermaidu](https://mermaid.js.org/) přímo do `README.md`, takže je GitHub zobrazí a změny jsou vidět v diffu. Fotky nebo exporty z Fritzingu či KiCadu patří do složky projektu.
