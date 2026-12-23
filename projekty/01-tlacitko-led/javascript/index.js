// Ovládá LED na desce a ukazuje její stav. Na desce běží firmware z ../firmware.
import { createInterface } from "node:readline";
import { ReadlineParser, SerialPort } from "serialport";

const BAUD = 57600;
const COMMANDS = new Set(["1", "0", "t"]);

const fail = (message) => {
  console.error(message);
  process.exit(1);
};

// Port se najde sám, případně: npm start -- /dev/cu.usbserial-XXXX
const path =
  process.argv[2] ?? (await SerialPort.list()).find((p) => p.vendorId)?.path;
if (!path) fail("Deska nenalezena. Zkontroluj USB kabel nebo zadej port.");

const board = new SerialPort({ path, baudRate: BAUD }, (error) => {
  if (error) fail(`Port nejde otevřít: ${error.message}`);
});
const lines = board.pipe(new ReadlineParser({ delimiter: "\n" }));

// Deska se po otevření portu restartuje a sama ohlásí stav.
// Některé desky se nerestartují, těm je potřeba o stav říct.
const ask = setTimeout(() => board.write("?"), 3000);
const giveUp = setTimeout(
  () => fail("Deska neodpovídá, je na ní nahraný firmware?"),
  6000,
);

const show = (line) => {
  if (line.trim() === "LED 1") console.log("LED svítí");
  if (line.trim() === "LED 0") console.log("LED nesvítí");
};

lines.once("data", (line) => {
  clearTimeout(ask);
  clearTimeout(giveUp);
  console.log("Připojeno. 1 = zapnout, 0 = vypnout, t = přepnout, q = konec");
  show(line);
  lines.on("data", show);

  const input = createInterface({ input: process.stdin });
  input.on("line", (text) => {
    const command = text.trim();
    if (command === "q") input.close();
    else if (COMMANDS.has(command)) board.write(command);
  });
  input.on("close", () => board.close());
});

board.on("close", (error) => {
  if (error) fail("Spojení s deskou se přerušilo.");
  process.exit(0);
});
