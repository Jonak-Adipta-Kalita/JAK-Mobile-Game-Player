from ppadb.client import Client as AdbClient
from pynput.keyboard import Listener
from among_us import AmongUs


client = AdbClient(host="127.0.0.1", port=5037) # Default is "127.0.0.1" and 5037
devices = client.devices()
if len(devices) == 0:
    print('No devices')
    quit()
device = devices[0]

game = str(input("What game you want to play? >> "))

if game.lower() in ["amongus", "among us"]:
    among_us = AmongUs(device=device)
    with Listener(
        on_press=among_us.on_press,
        on_release=among_us.on_release) as listener:
        listener.join()
else:
    print("No Game found!!")

### Commands to control phone
# device.shell('input touchscreen tap x y')
# device.shell('input touchscreen swipe x1 y1 x2 y2')
# device.shell('input keyevent eventID')
# device.shell('input text "Enter your text here"')
