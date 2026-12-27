import cv2


def frames():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("Camera 0 unavailable")
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                break
            yield frame
            if cv2.waitKey(1) & 255 == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()

detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_alt2.xml")


def faces(gray):
    return detector.detectMultiScale(gray, 1.2, 5, minSize=(40, 40))
