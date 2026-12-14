"""Write a random letter every 200 seconds in Notepad.
P = Pausar/Reanudar
ESC = Salir
"""

import time
import random
import string
import keyboard

keyboard.press_and_release('win+1')

TIME = 200

paused = False
inicio_pausa = 0

def toggle_pause():
    global paused, inicio_pausa, tiempo_inicial

    if not paused:
        paused = True
        inicio_pausa = time.time()
        print("Pausado")
    else:
        paused = False
        # Hace que el tiempo de pausa no cuente
        tiempo_inicial += time.time() - inicio_pausa
        print("Reanudado")

keyboard.add_hotkey("p", toggle_pause)

print("Pulsa P para pausar/reanudar.")
print("Pulsa ESC para salir.")

time.sleep(0.5)
tiempo_inicial = time.time()

while True:
    if keyboard.is_pressed("esc"):
        print("Programa finalizado.")
        break

    if paused:
        time.sleep(0.1)
        continue

    if time.time() - tiempo_inicial >= TIME:
        tiempo_inicial = time.time()
        random_letter = random.choice(string.ascii_lowercase)
        keyboard.write(random_letter)

    time.sleep(0.1)