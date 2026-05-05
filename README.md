# OCR com camera e EasyOCR

App simples em Python que abre a camera do dispositivo, captura um frame e roda OCR com EasyOCR.

## Instalar

Use Python 3.11 ou uma versao compativel com PyTorch/EasyOCR.

### macOS com Homebrew

```bash
/opt/homebrew/bin/python3.11 -m pip install --user --break-system-packages -r requirements.txt
```

O `--break-system-packages` e necessario no Python instalado pelo Homebrew por causa da protecao PEP 668. O `--user` faz a instalacao ficar no seu usuario, sem sobrescrever pacotes internos do Homebrew.

### Windows

```powershell
py -3.11 -m pip install -r requirements.txt
```

### Linux ou outros ambientes

```bash
python3.11 -m pip install -r requirements.txt
```

Na primeira execucao, o EasyOCR baixa os modelos para `.easyocr-models/` dentro deste projeto.

## Rodar

### macOS com Homebrew

```bash
/opt/homebrew/bin/python3.11 app.py
```

Ou, se o arquivo estiver executavel:

```bash
./app.py
```

### Windows

```powershell
py -3.11 app.py
```

### Linux ou outros ambientes

```bash
python3.11 app.py
```

## Controles

- `Espaco`: roda OCR no frame atual.
- `S`: salva o frame atual em `captura.png`.
- `Q` ou `Esc`: fecha o app.

## Permissao da camera no macOS

Se a camera nao abrir, permita acesso para o app que esta rodando o Python:

`Ajustes do Sistema > Privacidade e Seguranca > Camera`

Normalmente voce precisa liberar o Terminal, iTerm, VS Code ou Codex, dependendo de onde executou o app.

## Rodar em interpretador online

Use `app_online.py` quando o ambiente nao tiver camera ou interface grafica. Envie uma imagem para o interpretador e rode:

```bash
pip install easyocr opencv-python-headless torch torchvision
python app_online.py minha_imagem.png
```

Ele imprime o texto encontrado e salva a imagem anotada em `resultado_ocr.png`.

## Rodar pelo celular com camera

Use `app_mobile.py` quando quiser abrir o app no navegador do celular e tirar uma foto pela camera do dispositivo.

Instale:

```bash
pip install -r requirements_mobile.txt
```

Rode:

```bash
streamlit run app_mobile.py
```

Depois abra o link gerado pelo Streamlit no navegador do celular. O navegador vai pedir permissao para usar a camera.
