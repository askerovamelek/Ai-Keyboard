
import time
from config.settings import CLICK_DISTANCE, CLICK_COOLDOWN


class GestureHandler:
    """
    HandDetector-dan gələn lmList-i qəbul edir,
    hər düymə üçün state qaytarır: 'normal' | 'hover' | 'clicked'
    """

    def __init__(self):
        self._pressed      = False   # hazırda basılıdır?
        self._last_click   = 0.0     # son click vaxtı
        self.finger_close  = False   # barmaqlar yaxındır?

    def reset(self):
        
        self.finger_close = False

    def check(self, button, lmList: list, detector) -> str:
       
        if not lmList:
            return "normal"

        x, y = button.pos
        w, h = button.size

       
        ix, iy = lmList[8][0] * 2, lmList[8][1] * 2

        if not (x < ix < x + w and y < iy < y + h):
            return "normal"

        
        dist, _ = detector.findDistance(lmList[8][0:2], lmList[12][0:2])
        dist *= 2

        if dist < CLICK_DISTANCE:
            self.finger_close = True

            if not self._pressed:
                now = time.time()
                if now - self._last_click > CLICK_COOLDOWN:
                    self._last_click = now
                    self._pressed    = True
                    return "clicked"

        return "hover"

    def release(self):
       
        if not self.finger_close:
            self._pressed = False