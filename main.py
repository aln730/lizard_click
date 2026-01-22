import RPi.GPIO as GPIO
import uinput
import time


BUTTON_PIN = 17
LED_PIN = 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LED_PIN, GPIO.OUT)

device = uinput.Device([uinput.BTN_LEFT])

print("Ready")

try:
    while True:
        if GPIO.input(BUTTON_PIN) == GPIO.LOW:
            # Emit mouse click
            device.emit(uinput.BTN_LEFT, 1)  # Press
            device.emit(uinput.BTN_LEFT, 0)  # Release

            # Blink LED
            GPIO.output(LED_PIN, GPIO.HIGH)
            time.sleep(0.1)
            GPIO.output(LED_PIN, GPIO.LOW)

            # Debounce / prevent repeat
            time.sleep(0.3)

except KeyboardInterrupt:
    GPIO.cleanup()
