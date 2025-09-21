import cv2
import numpy as np

# Abrir a webcam (0 = câmera padrão)
cap = cv2.VideoCapture(0)

# Verificar se a câmera foi aberta corretamente
if not cap.isOpened():
    raise IOError("Não foi possível acessar a webcam")

while True:
    # Capturar frame da webcam
    ret, frame = cap.read()
    if not ret:
        print("Falha ao capturar o frame")
        break

    # Converter o frame para escala de cinza
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Converter de volta para BGR para exibir lado a lado
    gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # Concatenar as imagens lado a lado
    lado_a_lado = np.hstack((frame, gray_bgr))

    # Exibir o resultado
    cv2.imshow("Colorido e Cinza", lado_a_lado)

    # Sair do loop ao pressionar 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        br
