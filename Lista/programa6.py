import cv2

# Carrega a imagem
img = cv2.imread("Lista/doragonboru.jpg")

# Verifica se a imagem foi carregada corretamente
if img is None:
    raise FileNotFoundError("Não foi possível carregar a imagem 'exemplo.jpg'.")

# Seleciona uma região de interesse (ROI)
# Formato: img[y1:y2, x1:x2]
roi = img[50:200, 100:300]

# Exibe a imagem original e o recorte
cv2.imshow("Imagem Original", img)
cv2.imshow("Recorte da Imagem", roi)

# Aguarda até que uma tecla seja pressionada
cv2.waitKey(0)

# Fecha todas as janelas abertas
cv2.destroyAllWindows()
