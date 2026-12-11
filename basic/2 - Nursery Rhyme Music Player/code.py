"""Task Overview:
Whenever user presses either the A or B buttons:
    - A tune for a nursery rhyme of your choice plays note by note using play_tone()
    - You may look up the notes needed for this to work.
    - Additionally, you may choose to play a different, non-nursery rhyme song. It just so happens that nursery rhymes are typically short and simple.
"""
from adafruit_circuitplayground.express import cpx
import time
notes = [330, 294, 262, 294, 330, 330, 330,
         294, 294, 294, 330, 392, 392]

while True:
    if cpx.button_a or cpx.button_b:
        print("Playing music!")
        for note in notes:
            cpx.play_tone(note, 0.5)
            time.sleep(0.01)