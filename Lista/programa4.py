import cv2
import numpy as np

# Criar uma imagem em branco (500x500 pixels, 3 canais de cor)
img = np.zeros((500, 500, 3), dtype="uint8")

# Desenhar um retângulo verde preenchido
cv2.rectangle(img, (50, 50), (200, 200), (0, 255, 0), -1)

# Desenhar um círculo azul preenchido
cv2.circle(img, (300, 300), 50, (255, 0, 0), -1)

# Desenhar uma linha vermelha com espessura 5
cv2.line(img, (0, 0), (500, 500), (0, 0, 255), 5)

# Adicionar texto branco
cv2.putText(img, "Anderson", (150, 250),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

# Exibir a imagem
cv2.imshow("DragonballZ", img)

# Aguarda até que uma tecla seja pressionada
cv2.waitKey(0)

# Fecha todas as janelas abertas
cv2.destroyAllWindows()
