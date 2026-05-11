import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    invert = 255 - gray
    blur = cv2.GaussianBlur(invert, (21, 21), 0)
    inverted_blur = 255 - blur
    sketch = cv2.divide(gray, inverted_blur, scale=256.0)

    cv2.imshow("Live Sketch Filter", sketch)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()