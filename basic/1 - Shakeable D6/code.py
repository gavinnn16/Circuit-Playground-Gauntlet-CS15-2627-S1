"""Task Overview:
Whenever user shakes the Circuit Playground Express:
    - A random integer is chosen between 1-6.
    - The Circuit Playground Express lights up that many NeoPixels in a color of your choice.
"""
from adafruit_circuitplayground.express import cpx
import random
import time


cpx.pixels.brightness = 0.3
dice_roll = 0

while True:
    if cpx.shake():
        time.sleep(0.5)
        cpx.pixels.fill((0, 0, 0))
        print("Shake detected!")
        dice_roll = random.randint(1, 6)
        print(f"You rolled a {dice_roll}")
        for i in range(dice_roll):
            cpx.pixels[i] = (255, 0, 0)


