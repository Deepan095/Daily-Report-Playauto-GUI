import pyautogui
import time
from datetime import datetime


pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1.0

print ("Starting the daily report bot...")
time.sleep(2)

pyautogui.hotkey('win', 'r', interval=0.5)
time.sleep(1)
pyautogui.write('chrome', interval=0.25)
time.sleep(1)
pyautogui.press('enter', interval=0.25)
time.sleep(2)
pyautogui.hotkey('ctrl', 't', interval=0.5)
time.sleep(1)
pyautogui.write('https://www.bbc.com/news/articles/c3ek3gvdnj3o', interval=0.1)
time.sleep(1)
pyautogui.press('enter', interval=.25)
time.sleep(2)
pyautogui.moveTo(1159, 1168, duration=1)
pyautogui.dragTo(1458, 940, duration=1.5, button="left")
time.sleep(1)
pyautogui.hotkey('ctrl', 'c', interval=0.5)
time.sleep(1)   
pyautogui.hotkey('win', 'r', interval=0.5)
time.sleep(1)
pyautogui.write('wps', interval=0.25)
time.sleep(1)
pyautogui.press('enter', interval=0.25)
time.sleep(1)
pyautogui.hotkey('ctrl', 'n', interval=0.5)
time.sleep(2)
pyautogui.write("Date & Time")

pyautogui.press('tab')

pyautogui.write("Headline")

pyautogui.press('tab')

pyautogui.write("Comment")

pyautogui.press('enter')

current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

pyautogui.write(current_datetime)

pyautogui.press('tab')

pyautogui.hotkey('ctrl', 'v')

time.sleep(1)

pyautogui.hotkey('alt', 'h')
pyautogui.press('w')
pyautogui.press('a')
time.sleep(1)

pyautogui.press('right')

time.sleep(1)

pyautogui.write("This is the PyAutoGUI assignment")

pyautogui.hotkey('ctrl', 's')

time.sleep(2)

filename = "daily_report_" + datetime.now().strftime("%Y-%m-%d")

pyautogui.write(filename, interval=0.05)
time.sleep(1)
pyautogui.press('enter', interval=0.25)
time.sleep(1)
screenshot = pyautogui.screenshot()

screenshot.save(
    r"C:\Users\Logbase\Desktop\screenshot_"
    + datetime.now().strftime("%Y-%m-%d")
    + ".png"
)