import cv2
import easyocr
import numpy as np
from PIL import Image
import traceback
import os
import streamlit as st

_reader = None

def get_reader():
    global _reader
    if _reader is None:
        try:
            print("Initializing EasyOCR reader...")
            _reader = easyocr.Reader(['en'], gpu=False, model_storage_directory='/tmp/easyocr')
            print("EasyOCR reader initialized.")
        except Exception as e:
            print(f"FAILED to initialize EasyOCR: {e}")
            raise e
    return _reader

def preprocess_for_easyocr(pil_image: Image.Image) -> np.ndarray:
    max_dim = 800
    w, h = pil_image.size
    if max(w, h) > max_dim:
        ratio = max_dim / max(w, h)
        pil_image = pil_image.resize((int(w * ratio), int(h * ratio)))

    img = cv2.cvtColor(np.array(pil_image.convert("RGB")), cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return gray

def reconstruct_lines(results, y_tolerance: int = 20, min_conf: float = 0.2) -> str:
    valid = [item for item in results if item[2] >= min_conf]
    valid.sort(key=lambda x: x[0][0][1])
    rows = []
    for bbox, text, conf in valid:
        y_center = (bbox[0][1] + bbox[2][1]) / 2
        x_left = bbox[0][0]
        placed = False
        for row in rows:
            if abs(row["y"] - y_center) <= y_tolerance:
                row["items"].append((x_left, text))
                row["y"] = (row["y"] + y_center) / 2
                placed = True
                break
        if not placed:
            rows.append({"y": y_center, "items": [(x_left, text)]})
    formatted_lines = []
    for row in rows:
        row["items"].sort(key=lambda item: item[0])
        formatted_lines.append(" ".join(text for _, text in row["items"]))
    return "\n".join(formatted_lines)

def perform_ocr(image_file):
    try:
        raw_image = Image.open(image_file)
        processed_image = preprocess_for_easyocr(raw_image)
        reader = get_reader()
        results = reader.readtext(
            processed_image,
            detail=1,
            paragraph=False,
            beamWidth=5
        )
        return reconstruct_lines(results, y_tolerance=20, min_conf=0.25)
    except Exception as e:
        return f"Error: {str(e)}\n{traceback.format_exc()}"
