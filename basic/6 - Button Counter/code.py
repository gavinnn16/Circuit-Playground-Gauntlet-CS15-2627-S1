"""Task Overview:
Whenever the user presses Button A:
    - Increase the count by 1
Whenever the user presses Button B:
    - Decrease the count by 1
While the count is positive, the count should be represented with:
    - A yellow neopixel lit up in the ones place value
    - A red neopixel lit up in the tens place value
    - A blue neopixel lit up in the hundreds place value
    - If there is overlap, the color should appear as expected when those colors are mixed (ie: red and yellow make orange, blue and red make purple, blue and yellow make green, all 3 should make white in this case)
Do not allow the count to be negative
"""

from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.3
count = 0

while True:
    if cpx.button_a:
        count += 1
        while cpx.button_a:
            pass

    if cpx.button_b and count > 0:
        count -= 1
        while cpx.button_b:
            pass

    number = str(count)

    ones = int(number[-1])

    if len(number) >= 2:
        tens = int(number[-2])
    else:
        tens = 0

    if len(number) >= 3:
        hundreds = int(number[-3])
    else:
        hundreds = 0

    cpx.pixels.fill((0, 0, 0))

    for i in range(10):
        yellow = i < ones
        red = i < tens
        blue = i < hundreds

        if yellow and red and blue:
            cpx.pixels[i] = (255, 255, 255)
        elif yellow and red:
            cpx.pixels[i] = (255, 100, 0)
        elif red and blue:
            cpx.pixels[i] = (128, 0, 255)
        elif yellow and blue:
            cpx.pixels[i] = (0, 255, 0)
        elif yellow:
            cpx.pixels[i] = (255, 255, 0)
        elif red:
            cpx.pixels[i] = (255, 0, 0)
        elif blue:
            cpx.pixels[i] = (0, 0, 255)