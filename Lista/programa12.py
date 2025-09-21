import cv2
import numpy as np

# Criar uma imagem em branco (500x500 pixels, 3 canais de cor)
img = np.zeros((500, 500, 3), dtype="uint8")

# Função de callback para desenhar quando o botão esquerdo do mouse for clicado
def desenhar(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        # Desenhar um círculo verde no ponto clicado
        cv2.circle(img, (x, y), 20, (0, 255, 0), -1)

# Criar janela e associar a função de callback do mouse
cv2.namedWindow("Desenho")
cv2.setMouseCallback("Desenho", desenhar)

# Loop principal para exibir a imagem
while True:
    cv2.imshow("Desenho", img)

    # Sair do loop ao pressionar 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Fechar todas as janelas
cv2.destroyAllWindows()
