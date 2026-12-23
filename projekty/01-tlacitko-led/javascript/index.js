import five from "johnny-five";

// Port se najde sám, případně: npm start -- /dev/cu.usbserial-XXXX
const port = process.argv[2];
const board = new five.Board({ repl: false, ...(port && { port }) });

board.on("ready", () => {
  const led = new five.Led(5);
  // S pull-up odporem je stisknuté tlačítko LOW, knihovna to obrátí sama.
  const button = new five.Button({ pin: "A0", isPullup: true });

  led.off();
  button.on("press", () => {
    led.toggle();
    console.log(led.isOn ? "LED svítí" : "LED nesvítí");
  });

  board.on("exit", () => led.off());
  console.log("Připraveno, stiskni tlačítko. Konec: Ctrl+C");
});

board.on("error", (error) => {
  console.error(`Deska neodpovídá: ${error.message}`);
  process.exit(1);
});
