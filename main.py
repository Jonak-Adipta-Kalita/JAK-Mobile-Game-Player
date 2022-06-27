import time
from ppadb.client import Client as AdbClient


client = AdbClient(host="127.0.0.1", port=5037) # Default is "127.0.0.1" and 5037
devices = client.devices()

if len(devices) == 0:
    print('No devices')
    quit()

device = devices[0]

print(f'Connected to {device}')

def execute(command: str):
    device.shell(f"input {command}")
    time.sleep(1)

### Commands to control phone
# execute('touchscreen tap x y')
# execute('touchscreen swipe x1 y1 x2 y2')
# execute('keyevent eventID')
# execute('text "Enter your text here"')
