# OCR com camera e EasyOCR

App simples em Python que abre a camera do dispositivo, captura um frame e roda OCR com EasyOCR.

## Instalar

Use Python 3.11 ou uma versao compativel com PyTorch/EasyOCR.

### macOS com Homebrew

```bash
/opt/homebrew/bin/python3.11 -m pip install --user --break-system-packages -r requirements.txt
```

O `--break-system-packages` é necessario no Python instalado pelo Homebrew por causa da protecao PEP 668. O `--user` faz a instalacao ficar no seu usuario, sem sobrescrever pacotes internos do Homebrew.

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

