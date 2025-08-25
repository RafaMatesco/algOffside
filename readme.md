# Detector de Impedimento em Imagens

Este projeto em Python tem como objetivo analisar imagens de lances de futebol para verificar possíveis situações de impedimento.  
A ideia é simples: o usuário carrega uma imagem de um lance, o algoritmo processa a cena, identifica a linha de defesa e desenha uma linha paralela para determinar se o gol foi válido, impedido ou inconclusivo.

O caso inconclusivo é uma opinião minha que não está na regra oficial do esporte, acredito que quando o impedimento não pôde ser devidamente definido, o gol deve ser validado.

## Funcionalidades
- Upload de imagens via interface gráfica (Tkinter).
- Exibição da imagem carregada na própria aplicação.
- Processamento com OpenCV para detecção de jogadores e linhas do campo.
- Retorno de um dos três resultados:
  - **Gol válido**
  - **Impedido**
  - **Inconclusivo** (neste caso o gol é considerado válido)

## Tecnologias utilizadas
- **Python 3**
- **OpenCV (cv2)** → processamento e análise da imagem.
- **Pillow (PIL)** → exibição de imagens na interface Tkinter.
- **Tkinter** → interface gráfica para interação com o usuário.
- **NumPy** → manipulação numérica.

## Instalação
Clone o repositório e instale as dependências:

```bash
git clone https://github.com/RafaMatesco/algOffside.git
cd algOffside
pip install -r requirements.txt
