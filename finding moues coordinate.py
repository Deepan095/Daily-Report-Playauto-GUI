import pyautogui
import time

print("Move your mouse to the required position...")
time.sleep(5)

x, y = pyautogui.position()
print(f"Mouse position: X={x}, Y={y}")