"""Task Overview:
Whenever user touches a capacitive touch pad:
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
"""

from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.3
a1_on = False
a2_on = False
a3_on = False
a4_on = False
a5_on = False
a6_on = False
a7_on = False
while True:
    if cpx.touch_A1:
        a1_on = not a1_on
        if a1_on:
            cpx.pixels[5] = (255, 0, 0)
            cpx.pixels[6] = (255, 0, 0)
        else:
            cpx.pixels[5] = (0, 0, 0)
            cpx.pixels[6] = (0, 0, 0)

    if cpx.touch_A2:
        a2_on = not a2_on
        if a2_on:
            cpx.pixels[7] = (0, 255, 0)
            cpx.pixels[8] = (0, 255, 0)
        else:
            cpx.pixels[7] = (0, 0, 0)
            cpx.pixels[8] = (0, 0, 0)
    if cpx.touch_A3:
        a3_on = not a3_on
        if a3_on:
            cpx.pixels[9] = (0, 0, 255)
        else:
            cpx.pixels[9] = (0, 0, 0)


    if cpx.touch_A4:
        a4_on = not a4_on
        if a4_on:
            cpx.pixels[0] = (255, 255, 0)
        else:
            cpx.pixels[0] = (0, 0, 0)


    if cpx.touch_A5:
        a5_on = not a5_on
        if a5_on:
            cpx.pixels[1] = (255, 0, 255)
            cpx.pixels[2] = (255, 0, 255)
        else:
            cpx.pixels[1] = (0, 0, 0)
            cpx.pixels[2] = (0, 0, 0)


    if cpx.touch_A6:
        a6_on = not a6_on
        if a6_on:
            cpx.pixels[3] = (0, 255, 255)
        else:
            cpx.pixels[3] = (0, 0, 0)


    if cpx.touch_A7:
        a7_on = not a7_on
        if a7_on:
            cpx.pixels[4] = (255, 100, 0)
        else:
            cpx.pixels[4] = (0, 0, 0)
