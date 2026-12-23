#![no_std]
#![no_main]

use arduino_hal::prelude::*;
use panic_halt as _;

const BAUD: u32 = 57600;
const DEBOUNCE_MS: u8 = 20;

#[arduino_hal::entry]
fn main() -> ! {
    let dp = arduino_hal::Peripherals::take().unwrap();
    let pins = arduino_hal::pins!(dp);
    let mut serial = arduino_hal::default_serial!(dp, pins, BAUD);

    let mut led = pins.d5.into_output();
    // S pull-up odporem je stisknuté tlačítko LOW.
    let button = pins.a0.into_pull_up_input();

    let mut pressed = false;
    let mut changed_ms: u8 = 0;
    // Stav se pošle i po startu, aby aplikace poznala, že je deska připravená.
    let mut report = true;

    loop {
        // Smyčka nesmí čekat, jinak by se ztrácely příkazy nebo stisky.
        match serial.read() {
            Ok(b'1') => {
                led.set_high();
                report = true;
            }
            Ok(b'0') => {
                led.set_low();
                report = true;
            }
            Ok(b't') => {
                led.toggle();
                report = true;
            }
            Ok(b'?') => report = true,
            _ => {}
        }

        if button.is_low() == pressed {
            changed_ms = 0;
        } else {
            changed_ms += 1;
            if changed_ms >= DEBOUNCE_MS {
                changed_ms = 0;
                pressed = !pressed;
                if pressed {
                    led.toggle();
                    report = true;
                }
            }
        }

        if report {
            report = false;
            ufmt::uwriteln!(&mut serial, "LED {}", led.is_set_high() as u8).unwrap_infallible();
        }

        arduino_hal::delay_ms(1);
    }
}
