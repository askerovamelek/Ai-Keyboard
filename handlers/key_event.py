
from pynput.keyboard import Controller, Key, KeyCode


class KeyEventHandler:
    """
    Düymə mətninə görə pynput ilə real klaviatura hadisəsi göndərir,
    eyni zamanda ekranda göstəriləcək `finaltext`-i yeniləyir.
    """

    def __init__(self):
        self._keyboard  = Controller()
        self.finaltext  = ""

    def press(self, text: str) -> None:
        """
        Parametrlər:
            text — Button.text: 'A', 'BKSP', 'SPACE', 'ENTER' və s.
        """
        if text == "BKSP":
            self.finaltext = self.finaltext[:-1]
            self._keyboard.press(Key.backspace)

        elif text == "SPACE":
            self.finaltext += " "
            self._keyboard.press(Key.space)

        elif text == "ENTER":
            self.finaltext += "\n"
            self._keyboard.press(Key.enter)

        else:
            self.finaltext += text
            self._keyboard.press(KeyCode.from_char(text))

    def clear(self) -> None:
        """finaltext-i sıfırla."""
        self.finaltext = ""