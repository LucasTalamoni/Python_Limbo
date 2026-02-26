import cv2
import numpy as np

img = cv2.imread("./wallpaper.jpg")  # Substitua pelo nome da sua imagem
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Limiar
ret, thresh = cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)

# Ruído
kernel = np.ones((3,3),np.uint8)
morph = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

# Distância
dist = cv2.distanceTransform(morph, cv2.DIST_L2,5)
ret2, sure_fg = cv2.threshold(dist,0.7*dist.max(),255,0)
sure_fg = np.uint8(sure_fg)
unknown = cv2.subtract(thresh, sure_fg)

# Marcadores
ret3, markers = cv2.connectedComponents(sure_fg)
markers = markers + 1
markers[unknown==255] = 0

# Watershed
markers = cv2.watershed(img, markers)
img[markers==-1] = [0,255,0]

cv2.imwrite('watershed.jpg', img)