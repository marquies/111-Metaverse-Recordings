import cv2
import numpy as np
import os
import random

def extract_random_frame(video_path):
    cap = cv2.VideoCapture(video_path)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    random_frame_index = random.randint(0, frame_count - 1)
    cap.set(cv2.CAP_PROP_POS_FRAMES, random_frame_index)
    success, frame = cap.read()
    cap.release()
    return frame

#def resize_image(image, size=(300, 300)):
#    return cv2.resize(image, size)

def resize_image(image, size=(300, 300)):
    h, w = image.shape[:2]
    c = None if len(image.shape) < 3 else image.shape[2]
    aspect_ratio = w / h
    target_width, target_height = size
    if aspect_ratio > 1:
        # Breiter als hoch
        new_width = target_width
        new_height = int(new_width / aspect_ratio)
    else:
        # Höher als breit
        new_height = target_height
        new_width = int(new_height * aspect_ratio)
    resized_image = cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)
    # Erstellen eines neuen Bildes mit einheitlicher Größe, gefüllt mit schwarzen Pixeln
    final_image = np.zeros((target_height, target_width, c), dtype=np.uint8)
    y_center = (target_height - new_height) // 2
    x_center = (target_width - new_width) // 2
    final_image[y_center:y_center+new_height, x_center:x_center+new_width] = resized_image
    return final_image

def save_image(image, path):
    return cv2.imwrite(path, image)

# Pfad zum Verzeichnis mit den Videodateien
video_directory = '/Volumes/Storage/Diss-Dataset/tmp/metaverse-dataset/output-videos'
# Pfad zum Speichern der extrahierten Bilder
output_directory = 'tmp/frames'
os.makedirs(output_directory, exist_ok=True)

# Größe für die einheitlichen Bilder
uniform_size = (300, 300)

# Videos durchlaufen und Bilder extrahieren
for filename in os.listdir(video_directory):
    print(filename)
    if filename.endswith('.mp4'):  # Überprüfen Sie die Dateierweiterung
        video_path = os.path.join(video_directory, filename)
        frame = extract_random_frame(video_path)
        if frame is not None:
            resized_frame = resize_image(frame, uniform_size)
            output_path = os.path.join(output_directory, f"frame_{filename}.png")
            print(output_path)
            good = save_image(resized_frame, output_path)
            print(good)

print("Bilder wurden extrahiert und gespeichert.")