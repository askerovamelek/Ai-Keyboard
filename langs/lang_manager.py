from .en import EN
from .az import AZ
from .base_lang import BaseLang

LANGUAGES:list[BaseLang] = [EN(), AZ()]

class LangManager:
    def __init__(self):
        self._index=0

    @property
    def current(self) -> BaseLang:
        return LANGUAGES[self._index]

    def toggle(self) -> BaseLang:
        self._index = (self._index + 1) % len(LANGUAGES)
        return self.current