import pyautogui;
import keyboard;
import time;

time.sleep(3);

while not keyboard.is_pressed('esc'):
    x = 1101
    y = 235
    for i in range(3): 
        pyautogui.moveTo(x, y)
        time.sleep(2)
        pyautogui.click()
        time.sleep(0.1)
        pyautogui.hotkey("shift", "f10")
        time.sleep(0.1)
        pyautogui.press("tab")
        time.sleep(0.1)
        pyautogui.press("enter")
        time.sleep(0.1)
        pyautogui.press("enter")
        time.sleep(0.1)
        y += 25 
        pyautogui.press("f5")
    print(".", end="", flush=True)
    # time.sleep(2);

print("\nESC pressionado. Saindo...  "   );

# Sequencia de teclas
# click esquerdo
# shift + f10
# tab
# enter
# enter
# f5