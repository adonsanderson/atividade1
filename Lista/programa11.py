import cv2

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

    # Aplicar detecção de bordas com Canny
    bordas = cv2.Canny(frame, 100, 200)

    # Exibir o resultado
    cv2.imshow("Bordas", bordas)

    # Sair do loop ao pressionar 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Liberar recursos
cap.release()
cv2.destroyAllWindows()
