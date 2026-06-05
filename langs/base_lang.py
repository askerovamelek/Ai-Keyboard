from abc import ABC, abstractproperty

class BaseLang(ABC):

    @property
    @abstractproperty
    def name(self) -> str:
        "EN,AZ,TR, etc."

    @property
    @abstractproperty
    def layout(self) -> list:
        "Keyboard layout as a list of lists, e.g. [['Q', 'W', 'E'], ['A', 'S', 'D']]"