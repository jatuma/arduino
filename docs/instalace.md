# Instalace a příprava desky

Na desce běží firmware v Rustu. Aplikace v Pythonu a JavaScriptu běží v počítači a s deskou si povídají přes USB.

Desku připoj USB kabelem a ověř, že ji Mac vidí. Měl by přibýt port jako `cu.usbserial-…` nebo `cu.usbmodem…`:

```bash
ls /dev/cu.*
```

## Firmware: Rust

1. Nainstaluj Rust z [rustup.rs](https://rustup.rs/). Správnou nightly verzi si projekt stáhne sám podle `rust-toolchain.toml`.
2. Nainstaluj nástroje pro AVR:

   ```bash
   xcode-select --install
   ```
   ```bash
   brew tap osx-cross/avr
   ```
   ```bash
   brew install avr-gcc avrdude
   ```
   ```bash
   cargo +stable install ravedude
   ```

Postup vychází z [dokumentace avr-hal](https://github.com/Rahix/avr-hal#quickstart).

## Aplikace v počítači

- **Python:** [uv](https://docs.astral.sh/uv/), knihovny si projekt nainstaluje sám při prvním `uv run`.
- **JavaScript:** [Node.js](https://nodejs.org/) 20 nebo novější.
