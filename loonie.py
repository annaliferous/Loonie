# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()
from machine import Pin, PWM
import time

#headlight
led = Pin(23, Pin.OUT)

#eyes
red = PWM(Pin(25), freq=1000)
green = PWM(Pin(26), freq=1000)
blue = PWM(Pin(27), freq=1000)

#button
button = Pin(18, Pin.IN, Pin.PULL_UP)

blinking = False
led_state = 1
led.value(1)      # LED starts ON

last = 1

# colorchange
# Helper: set RGB with 0–1023 values
# eyes
red = PWM(Pin(25), freq=1000)
green = PWM(Pin(26), freq=1000)
blue = PWM(Pin(27), freq=1000)

# LED is an anode, so 3.3V instead of Ground!!!!!!
def set_rgb(r, g, b):
    red.duty(1023 - r)
    green.duty(1023 - g)
    blue.duty(1023 - b)
    
def fade_to(tr, tg, tb, steps=30, delay=0.01):
    sr = red.duty()
    sg = green.duty()
    sb = blue.duty()

    for i in range(steps + 1):
        r = int(sr + (tr - sr) * i / steps)
        g = int(sg + (tg - sg) * i / steps)
        b = int(sb + (tb - sb) * i / steps)
        set_rgb(r, g, b)
        time.sleep(delay)

    set_rgb(tr, tg, tb)

# start with yellow eyes
set_rgb(1023, 1023, 0)

while True:
    current = button.value()

    if last == 1 and current == 0:
        blinking = not blinking

        if blinking:
            fade_to(1023, 0, 0)      # red
        else:
            fade_to(1023, 1023, 0)   # yellow

        time.sleep_ms(200)

    last = current
    time.sleep_ms(20)

    if blinking:
        led_state = not led_state
        led.value(led_state)
        time.sleep(0.5)
    else:
        led.value(1)
        time.sleep_ms(20)


