import pyautogui
import time

# pyautogui.click -> para clicar 
# pyautogui.press -> apertar uma tecla
# pyautogui.write -> escrever um texto
# pyautogui.hotkey -> apertar combinação de tecla

# abrir navegador
pyautogui.press('win')
time.sleep(1)
pyautogui.write('edge')

pyautogui.press('enter')

time.sleep(2)
# Entrar no site
pyautogui.write('https://portal-bi.fitcard.com.br/')
pyautogui.press('enter')

time.sleep(10)

pyautogui.click(x=3556, y=638)
time.sleep(1)
pyautogui.write("wendel.teodoro@interno")
pyautogui.press('tab')
pyautogui.write("5KpEDTnc8u")
time.sleep(1)
pyautogui.press('tab')
pyautogui.press('tab')
pyautogui.press('enter')

# acessar BI
time.sleep(7)

pyautogui.click(x=2595, y=461)
pyautogui.write('Power')
pyautogui.press('enter')


time.sleep(3)

pyautogui.click(x=2591, y=663)

time.sleep(2)
pyautogui.write('prime')

time.sleep(3)

pyautogui.press('enter')

time.sleep(5)

pyautogui.press('tab')
pyautogui.write('Plataforma - meta')
pyautogui.press('enter')

time.sleep(8)
pyautogui.press('printscreen')
time.sleep(3)
pyautogui.click(x=2611, y=448)

# printar aprovadas
time.sleep(6)
pyautogui.write('aprovadas')
pyautogui.press('enter')

time.sleep(9)
pyautogui.press('printscreen')
time.sleep(3)
pyautogui.click(x=3386, y=584)     