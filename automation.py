import webbrowser
import subprocess
import pyautogui
import time

# Safety feature
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

# -----------------------------
# Open Browser
# -----------------------------
print("Opening Browser...")
webbrowser.open("https://www.google.com")

print("Browse manually...")
time.sleep(5)

# -----------------------------
# Open Paint
# -----------------------------
print("Opening Paint...")
subprocess.Popen("mspaint")

# Wait for Paint to open completely
time.sleep(10)

# -----------------------------
# Click inside Paint canvas
# -----------------------------
pyautogui.click(700, 450)

time.sleep(1)

# Move to drawing position
pyautogui.moveTo(700, 450, duration=1)

# Draw square
pyautogui.mouseDown()

pyautogui.moveRel(250, 0, duration=1)
pyautogui.moveRel(0, 250, duration=1)
pyautogui.moveRel(-250, 0, duration=1)
pyautogui.moveRel(0, -250, duration=1)

pyautogui.mouseUp()

time.sleep(1)

# -----------------------------
# Save Drawing
# -----------------------------
pyautogui.hotkey("ctrl", "s")

time.sleep(3)

pyautogui.write("MyDrawing")

time.sleep(1)

pyautogui.press("enter")

time.sleep(2)

pyautogui.press("enter")

print("Task Completed!")