import cv2
import numpy as np
from matplotlib import pyplot as plt

# 1. Criar uma imagem preta com círculos brancos (objetos artificiais)
img = np.zeros((300, 300, 3), dtype=np.uint8)
cv2.circle(img, (100, 150), 50, (255, 255, 255), -1)
cv2.circle(img, (170, 150), 50, (255, 255, 255), -1)
cv2.circle(img, (135, 90), 50, (255, 255, 255), -1)

# 2. Converter para escala de cinza
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. Threshold binário com Otsu
ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# 4. Remoção de ruídos com morfologia
kernel = np.ones((3,3), np.uint8)
opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

# 5. Região de fundo
sure_bg = cv2.dilate(opening, kernel, iterations=3)

# 6. Região de primeiro plano com distância
dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
ret, sure_fg = cv2.threshold(dist_transform, 0.5 * dist_transform.max(), 255, 0)

# 7. Área desconhecida
sure_fg = np.uint8(sure_fg)
unknown = cv2.subtract(sure_bg, sure_fg)

# 8. Marcação dos componentes
ret, markers = cv2.connectedComponents(sure_fg)
markers = markers + 1
markers[unknown == 255] = 0

# 9. Aplicar watershed
markers = cv2.watershed(img, markers)
img[markers == -1] = [0, 0, 255]  # Marcar bordas em vermelho

# 10. Mostrar resultados
plt.figure(figsize=(12, 6))
plt.subplot(1, 3, 1), plt.imshow(gray, cmap='gray')
plt.title('Imagem em tons de cinza'), plt.axis('off')
plt.subplot(1, 3, 2), plt.imshow(thresh, cmap='gray')
plt.title('Binarização'), plt.axis('off')
plt.subplot(1, 3, 3), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title('Watershed - Bordas em vermelho'), plt.axis('off')
plt.tight_layout()
plt.show()
