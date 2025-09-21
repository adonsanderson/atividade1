import cv2 # type: ignore
# Carregar imagem
img = cv2.imread("Lista/doragonboru.jpg")
# Exibir imagem em uma janela
cv2.imshow("goku", img)
# Espera até pressionar uma tecla
cv2.waitKey(0)
cv2.destroyAllWindows()