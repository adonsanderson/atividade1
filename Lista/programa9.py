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

    # Exibir o frame
    cv2.imshow("Webcam", frame)

    # Sair do loop ao pressionar 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Liberar recursos
cap.release()
cv2.destroyAllWindows()
