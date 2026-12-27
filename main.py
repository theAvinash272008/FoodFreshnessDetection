Warning: truncated output (original token count: 3633)
Total output lines: 717

# ============================================================
# RASPBERRY PI PICO FOOD FRESHNESS DETECTION
# MICROPYTHON - THONNY
# ============================================================
#
# GAS SENSOR  -> GP26 / ADC0
# IR SENSOR   -> GP9
# DHT11       -> GP22
#
# LCD 16x2 PARALLEL:
# RS -> GP10
# EN -> GP11
# D4 -> GP12
# D5 -> GP13
# D6 -> GP14
# D7 -> GP15
#
# BUZZER      -> GP8
# RED LED     -> GP7
# GREEN LED   -> GP6
#
# ============================================================

from machine import Pin, ADC
import dht
import time


# ============================================================
# PIN DEFINITIONS
# ============================================================

GAS_PIN = 26
IR_PIN = 9
DHT_PIN = 22

BUZZER_PIN = 8
RED_LED_PIN = 7
GREEN_LED_PIN = 6

LCD_RS = 10
LCD_EN = 11
LCD_D4 = 12
LCD_D5 = 13
LCD_D6 = 14
LCD_D7 = 15


# ============================================================
# FOOD FRESHNESS LIMITS
# ============================================================

MAX_TEMPERATURE = 37.0
MAX_HUMIDITY = 85.0

# Pico ADC = 0 to 65535
MAX_GAS = 30000


# ============================================================
# INITIALIZE HARDWARE
# ============================================================

gas_sensor = ADC(GAS_PIN)

ir_sensor = Pin(
    IR_PIN,
    Pin.IN
)

dht_sensor = dht.DHT11(
    Pin(DHT_PIN)
)

buzzer = Pin(
    BUZZER_PIN,
    Pin.OUT
)

red_led = Pin(
    RED_LED_PIN,
    Pin.OUT
)

green_led = Pin(
    GREEN_LED_PIN,
    Pin.OUT
)


# ============================================================
# INITIAL OUTPUTS
# ============================================================

buzzer.value(0)
red_led.value(0)
green_led.value(0)


# ============================================================
# LCD DRIVER
# ============================================================

class LCD:

    def __init__(
        self,
        rs,
        en,
        d4,
        d5,
        d6,
        d7
    ):

        self.rs = Pin(
            rs,
            Pin.OUT
        )

        self.en = Pin(
            en,
            Pin.OUT
        )

        self.data = [
            Pin(d4, Pin.OUT),
            Pin(d5, Pin.OUT),
            Pin(d6, Pin.OUT),
            Pin(d7, Pin.OUT)
        ]

        # LCD power-up delay
        time.sleep_ms(50)

        self.rs.value(0)
        self.en.value(0)

        # ====================================================
        # 4-BIT LCD INITIALIZATION
        # ====================================================

        self.send_nibble(0x03)
        time.sleep_ms(5)

        self.send_nibble(0x03)
        time.sleep_ms(5)

        self.send_nibble(0x03)
        time.sleep_ms(2)

        self.send_nibble(0x02)
        time.sleep_ms(2)

        # 4-bit, 2-line, 5x8 font
        self.command(0x28)

        # Display OFF
        self.command(0x08)

        # Clear
        self.command(0x01)
        time.sleep_ms(3)

        # Entry mode
        self.command(0x06)

        # Display ON, cursor OFF, blink OFF
        self.command(0x0C)

        # Final clear
        self.command(0x01)
        time.sleep_ms(3)


    # ========================================================
    # SEND 4 BITS
    # ========================================================

    def send_nibble(self, value):

        for i in range(4):

            self.data[i].value(
                (value >> i) & 1
            )

        # Enable HIGH
        self.en.value(1)

        time.sleep_us(2)

        # Enable LOW
        self.en.value(0)

        # LCD processing delay
        time.sleep_us(100)


    # ========================================================
    # SEND COMMAND
    # ========================================================

    def command(self, value):

        self.rs.value(0)

        self.send_nibble(
            (value >> 4) & 0x0F
        )

        self.send_nibble(
            value & 0x0F
        )

        # Clear and Home require longer delay
        if value == 0x01 or value == 0x02:
            time.sleep_ms(3)
        else:
            time.sleep_us(100)


    # ========================================================
    # WRITE ONE CHARACTER
    # ========================================================

    def write_char(self, value):

        self.rs.value(1)

        self.send_nibble(
            (value >> 4) & 0x0F
        )

        self.send_nibble(
            value & 0x0F
        )

        time.sleep_us(100)


    # ========================================================
    # WRITE STRING
    # ========================================================

    def write(self, text):

        # SAFETY: convert everything to string
        text = str(text)

        for char in text:

            self.write_char(
                ord(char)
            )

        time.sleep_ms(1)


    # ========================================================
    # CLEAR LCD
    # ========================================================

    def clear(self):

        self.command(0x01)

        # Extra delay after clear
        time.sleep_ms(3)


    # ========================================================
    # SET CURSOR
    # ========================================================

    def set_cursor(
        self,
        row,
        col
    ):

        if row == 0:

            address = 0x80 + col

        else:

            address = 0xC0 + col

        self.command(address)

        time.sleep_ms(1)


    # ========================================================
    # PRINT FIXED 16-CHARACTER LINE
    # ========================================================

    def print_line(
        self,
        row,
        text
    ):

        # ----------------------------------------------------
        # IMPORTANT FIX
        # Always convert input to string
        # ----------------------------------------------------

        text = str(text)

        # Maximum 16 characters
        if len(text) > 16:

            text = text[:16]

        # ----------------------------------------------------
        # Manual padding
        # Avoid .ljust() completely
        # ----------------------------------------------------

        while len(text) < 16:

            text = text + " "

        # ----------------------------------------------------
        # Move cursor
        # ----------------------------------------------------

        self.set_cursor(
            row,
            0
        )

        time.sleep_ms(2)

        # ----------------------------------------------------
        # Write 16 characters
        # ----------------------------------------------------
…133 tokens truncated… "DETECTION"
)

time.sleep_ms(2000)


lcd.print_line(
    0,
    "PLACE FOOD"
)

lcd.print_line(
    1,
    "IR SENSOR READY"
)

time.sleep_ms(1000)


# ============================================================
# READ GAS SENSOR
# ============================================================

def read_gas():

    return gas_sensor.read_u16()


# ============================================================
# BUZZER ALERT
# ============================================================

def bad_food_alert():

    # First beep

    buzzer.value(1)

    time.sleep_ms(250)

    buzzer.value(0)

    time.sleep_ms(150)

    # Second beep

    buzzer.value(1)

    time.sleep_ms(250)

    buzzer.value(0)

    time.sleep_ms(150)


# ============================================================
# NORMAL STATUS
# ============================================================

def food_good():

    green_led.value(1)
    red_led.value(0)
    buzzer.value(0)


# ============================================================
# BAD FOOD STATUS
# ============================================================

def food_bad():

    green_led.value(0)
    red_led.value(1)

    bad_food_alert()


# ============================================================
# MAIN PROGRAM
# ============================================================

while True:

    # ========================================================
    # CHECK IR SENSOR
    # ========================================================

    ir_value = ir_sensor.value()

    # Most IR obstacle sensors:
    # LOW  = object detected
    # HIGH = no object
    #
    # If yours is opposite, change:
    #
    # if ir_value == 0:
    #
    # to:
    #
    # if ir_value == 1:

    if ir_value == 0:

        # ====================================================
        # FOOD DETECTED
        # ====================================================

        lcd.print_line(
            0,
            "FOOD DETECTED"
        )

        lcd.print_line(
            1,
            "CHECKING..."
        )

        time.sleep_ms(700)


        # ====================================================
        # READ DHT11
        # ====================================================

        try:

            dht_sensor.measure()

            temperature = dht_sensor.temperature()

            humidity = dht_sensor.humidity()

        except Exception as e:

            lcd.print_line(
                0,
                "DHT11 ERROR"
            )

            lcd.print_line(
                1,
                "CHECK SENSOR"
            )

            red_led.value(1)
            green_led.value(0)
            buzzer.value(0)

            print(
                "DHT11 error:",
                e
            )

            time.sleep_ms(2000)

            continue


        # ====================================================
        # READ GAS
        # ====================================================

        gas_value = read_gas()


        # ====================================================
        # SERIAL MONITOR
        # ====================================================

        print(
            "----------------------------"
        )

        print(
            "Food detected"
        )

        print(
            "Temperature:",
            temperature,
            "C"
        )

        print(
            "Humidity:",
            humidity,
            "%"
        )

        print(
            "Gas:",
            gas_value
        )


        # ====================================================
        # CHECK FOOD QUALITY
        # ====================================================

        temperature_ok = (
            temperature <= MAX_TEMPERATURE
        )

        humidity_ok = (
            humidity <= MAX_HUMIDITY
        )

        gas_ok = (
            gas_value <= MAX_GAS
        )


        # ====================================================
        # FOOD GOOD
        # ====================================================

        if (
            temperature_ok and
            humidity_ok and
            gas_ok
        ):

            food_good()

            lcd.print_line(
                0,
                "FOOD IS GOOD"
            )

            lcd.print_line(
                1,
                "FRESH"
            )

            print(
                "STATUS: FOOD IS GOOD"
            )


        # ====================================================
        # FOOD BAD
        # ====================================================

        else:

            food_bad()

            lcd.print_line(
                0,
                "FOOD IS BAD"
            )

            lcd.print_line(
                1,
                "NOT FRESH"
            )

            print(
                "STATUS: FOOD IS BAD"
            )

            # ------------------------------------------------
            # SHOW REASON
            # ------------------------------------------------

            if not temperature_ok:

                print(
                    "Reason: High temperature"
                )

            if not humidity_ok:

                print(
                    "Reason: High humidity"
                )

            if not gas_ok:

                print(
                    "Reason: High gas"
                )


        # ====================================================
        # SHOW SENSOR VALUES
        # ====================================================

        time.sleep_ms(2000)


        # ----------------------------------------------------
        # Temperature + Humidity
        # ----------------------------------------------------

        line1 = (
            "T:" +
            str(temperature) +
            "C H:" +
            str(humidity)
        )

        lcd.print_line(
            0,
            line1
        )


        # ----------------------------------------------------
        # Gas
        # ----------------------------------------------------

        line2 = (
            "GAS:" +
            str(gas_value)
        )

        lcd.print_line(
            1,
            line2
        )

        time.sleep_ms(2000)


    else:

        # ====================================================
        # NO FOOD DETECTED
        # ====================================================

        green_led.value(0)
        red_led.value(0)
        buzzer.value(0)

        lcd.print_line(
            0,
            "NO FOOD"
        )

        lcd.print_line(
            1,
            "PLACE FOOD"
        )

        time.sleep_ms(300)
