import cv2

# Carrega a imagem
img = cv2.imread("doragonboru.jpg")

# Verifica se a imagem foi carregada corretamente
if img is None:
    raise FileNotFoundError("Não foi possível carregar a imagem 'exemplo.jpg'.")

# Cria a versão negativa da imagem
negativo = 255 - img

# Exibe a imagem original e a negativa
cv2.imshow("Imagem Original", img)
cv2.imshow("Imagem Negativa", negativo)

# Aguarda até que uma tecla seja pressionada
cv2.waitKey(0)

# Fecha todas as janelas abertas
cv2.destroyAllWindows()
