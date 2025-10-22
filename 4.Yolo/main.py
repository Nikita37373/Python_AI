import cv2;
from ultralytics import YOLO

image_file = "1.jpg"
image_file = "2.jpg"
image_file = "3.jpg"
image_file = "4.jpg"
image_file = "5.jpg"
image_file = "6.jpeg"
image_file = "bmw.jpg"
image_file = "women.jpg"
image_file = "panda.jpg"
image_file = "kitchen.jpg"
image_file = "12.mp4"

img = cv2.imread(image_file)

model = YOLO("yolov8n.pt")


result = model.predict(source = image_file, show = True)

result_matrix = result[0].plot() # отримуємо матрицю результатів зі міткою і рамкою

cv2.imshow("Результат розпізнавання фото", result_matrix)

cv2.waitKey(0)

cv2.destroyAllWindows()

print("Перевірка успішна :)")