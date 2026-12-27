# Food Freshness Detection

An embedded systems project that uses a Raspberry Pi Pico and environmental sensors to demonstrate a basic food freshness indication. The program reads gas, temperature, humidity, and IR presence values, then shows a status on a 16×2 LCD and uses LEDs and a buzzer for alerts.

![Prototype hardware setup](hardware-setup.jpeg)

## Hardware

- Raspberry Pi Pico
- Gas sensor with analog output
- IR obstacle or presence sensor
- DHT11 temperature and humidity sensor
- 16×2 HD44780-compatible LCD in 4-bit parallel mode
- Buzzer
- Red and green LEDs
- Jumper wires and suitable power connections

## Pin connections

| Component | Pico GPIO |
| --- | ---: |
| Gas sensor analog output | GP26 / ADC0 |
| IR sensor digital output | GP9 |
| DHT11 data | GP22 |
| Buzzer | GP8 |
| Red LED | GP7 |
| Green LED | GP6 |
| LCD RS | GP10 |
| LCD EN | GP11 |
| LCD D4 | GP12 |
| LCD D5 | GP13 |
| LCD D6 | GP14 |
| LCD D7 | GP15 |

Connect LCD power, ground, and contrast according to the display module requirements. Check the Pico and sensor voltage requirements before wiring; do not connect a 5 V signal directly to a Pico GPIO.

## Software and use

1. Install MicroPython on the Raspberry Pi Pico and open `main.py` in Thonny or another MicroPython editor.
2. Wire the components using the table above.
3. Confirm the IR module reports `0` when food is present. If it reports `1`, change the condition in the main loop as noted in the source comments.
4. Adjust `MAX_TEMPERATURE`, `MAX_HUMIDITY`, and `MAX_GAS` near the top of `main.py` for the sensor and demonstration setup.
5. Run the program on the Pico. When the IR sensor detects an object, the Pico reads the DHT11 and gas sensor, displays the readings and status, and signals the result with LEDs and the buzzer.

## How the demonstration decides status

The current program shows **FOOD IS GOOD** when all three readings are at or below the configured limits: 37 °C, 85% humidity, and a raw gas ADC reading of 30000. If any limit is exceeded, it shows **FOOD IS BAD** and sounds the buzzer. These are editable demonstration thresholds, not validated food safety limits. Sensor readings depend on the sensor model, calibration, placement, and food type.

## Limitations

This is an educational prototype. It does not identify food type, estimate remaining shelf life, or determine whether food is safe to eat. A raw gas sensor reading is not a calibrated measurement of spoilage, and temperature and humidity alone cannot establish food safety. Do not use this project to make food safety decisions.

## Project files

- `main.py` — MicroPython firmware
- `hardware-setup.jpeg` — prototype wiring photo

