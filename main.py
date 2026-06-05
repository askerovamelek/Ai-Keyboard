
import multiprocessing
from core.keyboard import KeyboardApp

if __name__ == "__main__":
    multiprocessing.freeze_support()   
    KeyboardApp().run()