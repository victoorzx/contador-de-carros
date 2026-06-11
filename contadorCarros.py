import cv2
import numpy as np

video = cv2.VideoCapture('contadordecarros.mp4')

fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=True)

ROI_Y_MIN = 230
ROI_Y_MAX = 360
ROI_X_MAX = 720
LINHA_X   = 350
AREA_MIN  = 900
COOLDOWN  = 25

contador = 0
ultimo_frame_contagem = -COOLDOWN
frame_id = 0

while True:
    ret, img = video.read()
    if not ret:
        break

    frame_id += 1
    img = cv2.resize(img, (960, 540))

    mascara = fgbg.apply(img)
    _, mascara = cv2.threshold(mascara, 200, 255, cv2.THRESH_BINARY)

    kernel = np.ones((5, 5), np.uint8)
    mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)
    mascara = cv2.dilate(mascara, kernel, iterations=2)

    roi = np.zeros_like(mascara)
    roi[ROI_Y_MIN:ROI_Y_MAX, :ROI_X_MAX] = mascara[ROI_Y_MIN:ROI_Y_MAX, :ROI_X_MAX]

    contornos, _ = cv2.findContours(roi, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contorno in contornos:
        area = cv2.contourArea(contorno)

        if area < AREA_MIN:
            continue

        x, y, w, h = cv2.boundingRect(contorno)
        cx = x + w // 2
        cy = y + h // 2

        cv2.rectangle(img, (x, y), (x + w, y + h), (255, 100, 0), 2)
        cv2.circle(img, (cx, cy), 5, (0, 0, 255), -1)

        if abs(cx - LINHA_X) < 30:
            if (frame_id - ultimo_frame_contagem) >= COOLDOWN:
                contador += 1
                ultimo_frame_contagem = frame_id
                print(f"Carro {contador} contado! (frame {frame_id})")

    em_cooldown = (frame_id - ultimo_frame_contagem) < COOLDOWN
    cor_linha = (0, 0, 255) if em_cooldown else (0, 255, 0)

    cv2.rectangle(img, (0, ROI_Y_MIN), (ROI_X_MAX, ROI_Y_MAX), (0, 255, 255), 1)
    cv2.line(img, (LINHA_X, ROI_Y_MIN), (LINHA_X, ROI_Y_MAX), cor_linha, 3)

    cv2.rectangle(img, (10, 10), (300, 70), (0, 0, 0), -1)
    cv2.putText(img, f'Carros contados: {contador}',
                (18, 52), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 0), 2)

    cv2.imshow('Contador de Carros', img)

    if cv2.waitKey(20) == 27:
        break

print(f'\n===== TOTAL FINAL: {contador} carros =====')
video.release()
cv2.destroyAllWindows()