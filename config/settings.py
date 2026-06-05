# config/settings.py

import cv2

# ── Kamera ────────────────────────────────
CAM_INDEX   = 0
CAM_WIDTH   = 1280
CAM_HEIGHT  = 720
CAM_BACKEND = cv2.CAP_DSHOW
CAM_BUFFER  = 1
CAM_FPS     = 30

# ── Əl izləmə ─────────────────────────────
DETECTION_CONFIDENCE = 0.6   # 0.8 → 0.6 — daha sürətli

# ── Düymə ölçüləri ────────────────────────
BW  = 80
BH  = 60
GAP = 15

# ── Layout başlanğıc nöqtəsi ──────────────
START_X = 20
START_Y = 60

# ── Gesture ───────────────────────────────
CLICK_DISTANCE = 30
CLICK_COOLDOWN = 0.9

# ── Hotkey-lər ────────────────────────────
HOTKEY_QUIT = 'q'