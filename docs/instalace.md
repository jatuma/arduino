# Instalace a příprava desky

Desku připoj USB kabelem a ověř, že ji Mac vidí. Měl by přibýt port jako `cu.usbserial-…` nebo `cu.usbmodem…`:

```bash
ls /dev/cu.*
```

Python a JavaScript potřebují na desce firmware Firmata, Rust ho při nahrání přepíše. **Po přechodu z Rustu zpět na Python nebo JavaScript je proto potřeba Firmatu nahrát znovu.**

## Python a JavaScript: Firmata

1. Nainstaluj [Arduino IDE](https://www.arduino.cc/en/software).
2. Vyber desku **Arduino UNO** a její port.
3. Otevři *File → Examples → Firmata → StandardFirmata*. Pokud tam není, nainstaluj v Library Manageru knihovnu **Firmata**.
4. Klikni na *Upload*.

Dále je potřeba [uv](https://docs.astral.sh/uv/) pro Python a [Node.js](https://nodejs.org/) pro JavaScript.

## Rust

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
