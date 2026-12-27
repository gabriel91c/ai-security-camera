import argparse
import os
import time

import cv2
import requests
from camera import faces, frames


def notify(frame):
    token = os.environ["TELEGRAM_TOKEN"]
    chat = os.environ["TELEGRAM_CHAT_ID"]
    ok, photo = cv2.imencode(".jpg", frame)
    if not ok:
        raise RuntimeError("Cannot encode image")
    try:
        response = requests.post(f"https://api.telegram.org/bot{token}/sendPhoto",
                                 data={"chat_id": chat}, files={"photo": ("frame.jpg", photo.tobytes())},
                                 timeout=8)
        if not response.ok:
            print("Telegram rejected the request", response.status_code)
    except requests.RequestException:
        print("Telegram unavailable")


parser = argparse.ArgumentParser()
parser.add_argument("--send", action="store_true")
args = parser.parse_args()
previous = None
last = float("-inf")
for frame in frames():
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    if previous is not None:
        changed = cv2.absdiff(previous, gray) > 25
        if changed.mean() > 0.02 and len(faces(gray)) and time.monotonic() - last >= 30:
            last = time.monotonic()
            print("Motion and face detected")
            if args.send:
                notify(frame)
    previous = gray
    cv2.imshow("Motion", frame)
