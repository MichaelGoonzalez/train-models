import cv2
import time
import os

cpt = 0
maxFrames = 5000
count = 0

# Carpeta donde se guardarán las imágenes (dentro del mismo proyecto)
output_dir = os.path.join(os.getcwd(), "images")
os.makedirs(output_dir, exist_ok=True)  # Crea la carpeta si no existe

cap = cv2.VideoCapture('coonteo1.mkv')

while cpt < maxFrames:
    ret, frame = cap.read()
    if not ret:
        break

    count += 1
    if count % 3 != 0:
        continue

    frame = cv2.resize(frame, (1080, 500))
    cv2.imshow("test window", frame)

    # Guardar imagen en carpeta local "images"
    filename = os.path.join(output_dir, f"pack-b_{cpt}.jpg")
    cv2.imwrite(filename, frame)

    cpt += 1
    if cv2.waitKey(5) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
