import time
import threading
import pyautogui
from pynput import keyboard

# Click status variable (if True, auto-click is executed)
clicking = False


def click_loop():
    """
    A loop that automatically clicks the mouse at regular intervals 
    while the click is active.
    """
    global clicking

    while True:
        if clicking:
            pyautogui.click()
            time.sleep(0.05)  # Adjust click speed (smaller values ​​mean faster)
        else:
            time.sleep(0.01)  # Wait to reduce CPU usage


def on_press(key):
    """
    A function that controls automatic clicking based on keyboard input.
    """
    global clicking

    try:
        # F4 key Click Start
        if key == keyboard.Key.f4:
            clicking = True
            print("🟢 Start Auto Click (F4)")

        # Stop clicking the F3 key
        elif key == keyboard.Key.f3:
            clicking = False
            print("🔴 Stop auto-clicking (F3)")

        # ESC key ends the program
        elif key == keyboard.Key.esc:
            clicking = False
            print("⛔ Exit with ESC")
            return False # End listener

    except Exception as e:
        print("Keystroke processing error:", e)


# The program will stop immediately 
# when you move the mouse to the upper left of the screen.
pyautogui.FAILSAFE = True


# Run auto-click in background thread
t = threading.Thread(target=click_loop, daemon=True)
t.start()


# Program guide message output
print("F4 = Start / F3 = Stop / ESC = Exit")


# Run keyboard event listener
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
