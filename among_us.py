from pynput.keyboard import Key


class AmongUs:
    def __init__(self, device):
        self.device = device
    
    def on_press(self, key):
        if not "char" in dir(key):
            return

        print(key.char)
            
        if key.char == "w":
            self.device.shell('input touchscreen tap 280 706')
        elif key.char == "s":
            self.device.shell('input touchscreen tap 282 1030')
        elif key.char == "a":
            self.device.shell('input touchscreen tap 116 879')
        elif key.char == "d":
            self.device.shell('input touchscreen tap 413 879')

    def on_release(self, key):
        pass
