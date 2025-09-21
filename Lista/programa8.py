import cv2

# Carregar a imagem
img = cv2.imread("Lista/doragonboru.jpg")

# Verificar se a imagem foi carregada corretamente
if img is None:
    raise FileNotFoundError("Não foi possível carregar a imagem 'exemplo.jpg'")

# Aplicar filtro Gaussian Blur
gauss = cv2.GaussianBlur(img, (7, 7), 0)

# Aplicar filtro Median Blur
median = cv2.medianBlur(img, 7)

# Exibir imagens
cv2.imshow("Original", img)
cv2.imshow("Gaussian Blur", gauss)
cv2.imshow("Median Blur", median)

# Aguardar qualquer tecla e fechar janelas
cv2.waitKey(0)
cv2.destroyAllWindows()
