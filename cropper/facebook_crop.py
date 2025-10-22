# utils/image_utils.py
from PIL import Image
import io
import cv2
import numpy as np
import os


FB_SIZES = {
    "feed": (1200, 630),
    "square": (1080, 1080),
    "vertical": (1080, 1350),
    "cover (1200x675)": (1200, 675),
}

def detect_face_bbox(pil_img: Image.Image, scale_factor=1.1, min_neighbors=5):
    """
    Trả về bbox (left, top, right, bottom) của khuôn mặt lớn nhất trong ảnh.
    Nếu không tìm thấy trả về None.
    """
    cv_img = cv2.cvtColor(np.array(pil_img.convert("RGB")), cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
    cascade = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade)
    faces = face_cascade.detectMultiScale(gray, scale_factor, min_neighbors)
    if len(faces) == 0:
        return None
    x, y, w, h = max(faces, key=lambda r: r[2] * r[3])
    return (int(x), int(y), int(x + w), int(y + h))

def expand_bbox(bbox, img_size, margin=0.6):
    """Mở rộng bbox theo margin (phần trăm so với kích thước bbox) và giữ trong ảnh."""
    left, top, right, bottom = bbox
    w = right - left
    h = bottom - top
    cx = left + w / 2
    cy = top + h / 2
    new_w = w * (1 + margin)
    new_h = h * (1 + margin)
    img_w, img_h = img_size
    nl = max(0, int(cx - new_w / 2))
    nt = max(0, int(cy - new_h / 2))
    nr = min(img_w, int(cx + new_w / 2))
    nb = min(img_h, int(cy + new_h / 2))
    return (nl, nt, nr, nb)
