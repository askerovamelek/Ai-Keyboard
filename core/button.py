# ─────────────────────────────────────────
#  core/button.py
# ─────────────────────────────────────────

import cv2
import numpy as np
from PIL import ImageFont, ImageDraw, Image
from config.settings import BW, BH

FONT_PATH = "C:/Windows/Fonts/arial.ttf"


def draw_glass(img: np.ndarray, x: int, y: int, w: int, h: int,
               color: tuple, alpha: float) -> None:
    overlay = img.copy()
    cv2.rectangle(overlay, (x, y), (x + w, y + h), color, cv2.FILLED)
    cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0, img)
    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 255, 255), 1)


def draw_text(img: np.ndarray, text: str, x: int, y: int, size: int = 28) -> None:
    font     = ImageFont.truetype(FONT_PATH, size)
    img_pil  = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    draw     = ImageDraw.Draw(img_pil)
    draw.text((x, y), text, font=font, fill=(255, 255, 255))
    result   = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
    img[:] = result  # orijinal img-i dəyiş


class Button:
    def __init__(self, pos: list, text: str, size: list = None):
        self.pos  = pos
        self.text = text
        self.size = size if size else [BW, BH]

    def draw(self, img: np.ndarray, state: str = "normal") -> np.ndarray:
        x, y = self.pos
        w, h = self.size

        if state == "clicked":
            color, alpha = (80, 220, 120), 0.75
        elif state == "hover":
            color, alpha = (180, 100, 230), 0.55
        else:
            color, alpha = (200, 180, 255), 0.28

        draw_glass(img, x, y, w, h, color, alpha)

        fs = 28 if len(self.text) == 1 else 20
        draw_text(img, self.text, x + 8, y + 10, size=fs)
        return img