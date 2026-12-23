#![no_std]
#![no_main]

use panic_halt as _;

const DEBOUNCE_MS: u32 = 20;

#[arduino_hal::entry]
fn main() -> ! {
    let dp = arduino_hal::Peripherals::take().unwrap();
    let pins = arduino_hal::pins!(dp);

    let mut led = pins.d5.into_output();
    // S pull-up odporem je stisknuté tlačítko LOW.
    let button = pins.a0.into_pull_up_input();

    loop {
        if button.is_low() {
            led.toggle();
            arduino_hal::delay_ms(DEBOUNCE_MS);
            while button.is_low() {}
            arduino_hal::delay_ms(DEBOUNCE_MS);
        }
    }
}
