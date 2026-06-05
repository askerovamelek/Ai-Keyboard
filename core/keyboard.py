# core/keyboard.py

import cv2
import mediapipe as mp
import numpy as np
import multiprocessing as mproc
import queue

from config.settings import (
    CAM_INDEX, CAM_WIDTH, CAM_HEIGHT,
    BW, BH, GAP, START_X, START_Y,
    HOTKEY_QUIT,
)
from core.button import Button, draw_glass
from handlers.gesture import GestureHandler
from handlers.key_event import KeyEventHandler
from langs.lang_manager import LangManager

DETECT_W = 320
DETECT_H = 240
SCALE_X  = CAM_WIDTH  / DETECT_W
SCALE_Y  = CAM_HEIGHT / DETECT_H



def _hand_process(frame_q: mproc.Queue, result_q: mproc.Queue):
    """
    Bu funksiya ayrıca process-də başlayır.
    MediaPipe burada işləyir — ana proses donmur.
    """
    hands_mp = mp.solutions.hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5,
    )

    while True:
        try:
            frame = frame_q.get(timeout=1)
        except Exception:
            continue

        if frame is None:   # dayandırma siqnalı
            break

        small = cv2.resize(frame, (DETECT_W, DETECT_H))
        rgb   = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        res   = hands_mp.process(rgb)

        lmList = []
        if res.multi_hand_landmarks:
            for lm in res.multi_hand_landmarks[0].landmark:
                lmList.append([
                    int(lm.x * DETECT_W * SCALE_X),
                    int(lm.y * DETECT_H * SCALE_Y),
                ])

        # köhnə nəticəni sil, yenisini qoy
        while not result_q.empty():
            try: result_q.get_nowait()
            except: pass
        result_q.put(lmList)

    hands_mp.close()



def _dist(p1, p2):
    return ((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2) ** 0.5



class MPGestureHandler(GestureHandler):
    def check(self, button, lmList, detector=None) -> str:
        if not lmList:
            return "normal"

        x, y = button.pos
        w, h = button.size
        ix, iy = lmList[8][0], lmList[8][1]

        if not (x < ix < x + w and y < iy < y + h):
            return "normal"

        import time
        dist = _dist(lmList[8], lmList[12])

        if dist < 30:   # CLICK_DISTANCE
            self.finger_close = True
            if not self._pressed:
                now = time.time()
                if now - self._last_click > 0.9:   # CLICK_COOLDOWN
                    self._last_click = now
                    self._pressed    = True
                    return "clicked"

        return "hover"



class KeyboardApp:

    def __init__(self):
        self.lang_mgr = LangManager()
        self.gesture  = MPGestureHandler()
        self.keyevent = KeyEventHandler()
        self.buttons  = self._build_buttons()

    def _build_buttons(self):
        buttons = []
        for j, row in enumerate(self.lang_mgr.current.layout):
            for i, key in enumerate(row):
                bx = START_X + i * (BW + GAP)
                by = START_Y + j * (BH + GAP)
                buttons.append(Button([bx, by], key))

        row_y = START_Y + 4 * (BH + GAP)
        buttons.append(Button([START_X,             row_y], "BKSP",  size=[130, BH]))
        buttons.append(Button([START_X + 145,       row_y], "SPACE", size=[420, BH]))
        buttons.append(Button([START_X + 145 + 435, row_y], "LANG",  size=[100, BH]))
        buttons.append(Button(
            [START_X + 10 * (BW + GAP), START_Y + 2 * (BH + GAP)],
            "ENTER", size=[130, BH]
        ))
        return buttons

    def _toggle_lang(self):
        self.lang_mgr.toggle()
        self.buttons = self._build_buttons()

    def _draw_panel(self, img):
        panel_y = START_Y + 5 * (BH + GAP) + 10
        draw_glass(img, 20, panel_y, 1240, 70, (200, 180, 255), 0.25)
        cv2.putText(img, f"[{self.lang_mgr.current.name}]  Text Input Field",
                    (30, panel_y - 5),
                    cv2.FONT_HERSHEY_PLAIN, 1.3, (200, 180, 255), 1)
        cv2.putText(img,
                    self.keyevent.finaltext.replace("\n", " ") + "|",
                    (30, panel_y + 52),
                    cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255), 2)

    def run(self):
        # ── Kamera ────────────────────────────────────────────────────────────
        cap = cv2.VideoCapture(CAM_INDEX, cv2.CAP_DSHOW)
        cap.set(cv2.CAP_PROP_BUFFERSIZE,   1)
        cap.set(cv2.CAP_PROP_FPS,          30)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH,  CAM_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_HEIGHT)

        # ── Ayrıca process başlat ─────────────────────────────────────────────
        frame_q  = mproc.Queue(maxsize=1)
        result_q = mproc.Queue(maxsize=1)
        proc = mproc.Process(
            target=_hand_process, args=(frame_q, result_q), daemon=True
        )
        proc.start()

        lmList  = []
        frame_n = 0

        try:
            while True:
                ret, img = cap.read()
                if not ret:
                    continue

                # Hər 2-ci frame-i axtarış process-inə göndər
                frame_n += 1
                if frame_n % 2 == 0:
                    if not frame_q.full():
                        frame_q.put_nowait(img.copy())

                # Nəticə hazırdırsa al, yoxdursa əvvəlkini saxla
                try:
                    lmList = result_q.get_nowait()
                except:
                    pass

                self.gesture.reset()
                for button in self.buttons:
                    state = self.gesture.check(button, lmList)
                    if state == "clicked":
                        if button.text == "LANG":
                            self._toggle_lang()
                        else:
                            self.keyevent.press(button.text)
                    button.draw(img, state)

                self.gesture.release()
                self._draw_panel(img)

                cv2.imshow("AI Keyboard", img)
                if cv2.waitKey(1) & 0xFF == ord(HOTKEY_QUIT):
                    break

        finally:
            frame_q.put(None)   # process-i dayandır
            proc.join(timeout=3)
            cap.release()
            cv2.destroyAllWindows()