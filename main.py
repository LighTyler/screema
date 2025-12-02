import time
import threading

from screeninfo import get_monitors
from pynput.mouse import Controller, Listener

mouse = Controller()

screen = get_monitors()[0]

stop = False

mouse_handler = threading.Event()

def on_move(*_):
    global stop

    if not mouse_handler.is_set():
        stop = True
    else:
        mouse_handler.clear()


listener = Listener(on_move=on_move)
listener.start()

def main():
    xchange = 4
    ychange = -3

    while not stop:
        x, y = mouse.position
        if x >= screen.width-10 or x <= 10:
            xchange *= -1
        if y >= screen.height-10 or y <= 50:
            ychange *= -1

        mouse_handler.set()
        mouse.position = (x+xchange, y+ychange)

        time.sleep(0.01)

if __name__ == "__main__":
    main()