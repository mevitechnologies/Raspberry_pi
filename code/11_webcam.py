import cv2

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Camera not found")
try:
    ok, frame = cap.read()
    if not ok:
        raise RuntimeError("Frame capture failed")
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cv2.imwrite("original.jpg", frame)
    cv2.imwrite("gray.jpg", gray)
finally:
    cap.release()
