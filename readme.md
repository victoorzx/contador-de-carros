# 🚗 Contador de Carros com OpenCV

Este é um projeto de Visão Computacional que utiliza processamento digital de imagens para detectar, rastrear e contar veículos em movimento em um vídeo de tráfego. O sistema utiliza técnicas de subtração de fundo, operações morfológicas e detecção de contornos para realizar a contagem automatizada.

---

## 🛠️ Tecnologias e Ferramentas

* **Python 3.11.9**
* **OpenCV (`cv2`)**: Para captura de vídeo, manipulação de frames, subtração de fundo e desenho de overlays.
* **NumPy**: Para manipulação eficiente das matrizes de imagem (máscaras e regiões de interesse).
* **Ambiente Virtual (`venv`)**: Para isolamento e gerenciamento de dependências.

---

## 🔬 Como o Código Funciona

O pipeline de processamento do projeto segue os seguintes passos estruturais:

1. **Subtração de Fundo (MOG2):** Isola os objetos em movimento (carros) do fundo estático da cena.
2. **Filtragem Morfológica (`MORPH_OPEN` e `Dilate`):** Remove ruídos gerados por sombras ou folhas, e une partes fragmentadas de um mesmo veículo.
3. **Região de Interesse (ROI):** Define uma área específica da tela ($Y$ de 230 a 360 e $X$ até 720) onde o processamento ocorre, otimizando o desempenho.
4. **Detecção de Contornos e Centroides:** Encontra os contornos dos objetos que possuem área maior que $900px²$ e calcula o ponto central ($cx, cy$) de cada veículo.
5. **Linha de Contagem com Cooldown:** Quando o centroide de um carro cruza a coordenada $X = 350$, o contador é incrementado. Um mecanismo de *cooldown* de 25 frames impede que o mesmo carro seja contado múltiplas vezes seguidas.

---
