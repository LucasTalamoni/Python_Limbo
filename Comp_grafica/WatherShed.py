import cv2
import numpy as np
from matplotlib import pyplot as plt

# 1. Carregar a imagem e converter para escala de cinza
img = cv2.imread(r'CAMINHO\DA\IMAGEM.jpg')  # Substituir pelo nome ou caminho da imagem
if img is None:
    raise FileNotFoundError("Imagem não encontrada. Verifique o caminho e o nome do arquivo.")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 2. Aplicar um filtro de binarização (thresholding) com Otsu
ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# 3. Remover ruídos com operações morfológicas
kernel = np.ones((3,3), np.uint8)
opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

# 4. Obter região de fundo com dilatação
sure_bg = cv2.dilate(opening, kernel, iterations=3)

# 5. Obter região de primeiro plano com distância euclidiana
dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
ret, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)

# 6. Obter área desconhecida (bordas)
sure_fg = np.uint8(sure_fg)
unknown = cv2.subtract(sure_bg, sure_fg)

# 7. Marcar os rótulos dos componentes conectados
ret, markers = cv2.connectedComponents(sure_fg)

# Adicionar 1 a todos os rótulos para que o fundo não seja 0
markers = markers + 1

# Marcar a área desconhecida como 0
markers[unknown == 255] = 0

# 8. Aplicar a transformada watershed
markers = cv2.watershed(img, markers)

# Marcar os contornos encontrados em vermelho
img[markers == -1] = [0, 0, 255]

# 9. Exibir resultado
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title('Segmentação com Watershed'), plt.axis('off')
plt.subplot(1, 2, 2), plt.imshow(markers, cmap='nipy_spectral')
plt.title('Mapa de Regiões'), plt.axis('off')
plt.show()
