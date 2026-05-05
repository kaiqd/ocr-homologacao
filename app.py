#!/opt/homebrew/bin/python3.11
from __future__ import annotations

import sys
from dataclasses import dataclass

try:
    import cv2
    import easyocr
except ImportError as exc:
    missing_package = exc.name or "uma dependencia"
    print(
        f"Pacote nao encontrado: {missing_package}\n\n"
        "Instale as dependencias sem ambiente virtual com:\n"
        "  /opt/homebrew/bin/python3.11 -m pip install --user --break-system-packages -r requirements.txt\n\n"
        "Depois rode:\n"
        "  /opt/homebrew/bin/python3.11 app.py\n"
        "ou:\n"
        "  ./app.py"
    )
    sys.exit(1)


WINDOW_CAMERA = "Camera - EasyOCR"
WINDOW_RESULT = "Resultado OCR"


@dataclass(frozen=True)
class OcrConfig:
    languages: tuple[str, ...] = ("pt", "en")
    camera_index: int = 0
    confidence_threshold: float = 0.35
    model_storage_directory: str = ".easyocr-models"


def build_reader(config: OcrConfig) -> easyocr.Reader:
    print("Carregando EasyOCR. Na primeira execucao pode demorar um pouco...")
    return easyocr.Reader(
        list(config.languages),
        gpu=False,
        model_storage_directory=config.model_storage_directory,
    )


def open_camera(camera_index: int) -> cv2.VideoCapture:
    capture = cv2.VideoCapture(camera_index)
    if not capture.isOpened():
        raise RuntimeError(
            "Nao consegui abrir a camera. Verifique se o macOS permitiu acesso "
            "a camera para o Terminal/Codex e se nao existe outro app usando a camera."
        )

    capture.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    capture.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    return capture


def draw_ocr_result(frame, detections, min_confidence: float):
    output = frame.copy()
    text_lines: list[str] = []

    for box, text, confidence in detections:
        if confidence < min_confidence:
            continue

        points = [(int(x), int(y)) for x, y in box]
        for start, end in zip(points, points[1:] + points[:1]):
            cv2.line(output, start, end, (0, 255, 0), 2)

        label = f"{text} ({confidence:.0%})"
        x, y = points[0]
        cv2.putText(
            output,
            label,
            (x, max(y - 10, 25)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2,
            cv2.LINE_AA,
        )
        text_lines.append(text)

    return output, text_lines


def run_app(config: OcrConfig) -> None:
    reader = build_reader(config)
    capture = open_camera(config.camera_index)

    print("Camera aberta.")
    print("Controles: ESPACO = ler texto | S = salvar frame | Q ou ESC = sair")

    last_result = None

    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                print("Nao consegui ler um frame da camera.")
                break

            preview = frame.copy()
            cv2.putText(
                preview,
                "ESPACO: OCR | S: salvar | Q/ESC: sair",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2,
                cv2.LINE_AA,
            )
            cv2.imshow(WINDOW_CAMERA, preview)

            if last_result is not None:
                cv2.imshow(WINDOW_RESULT, last_result)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break

            if key == ord("s"):
                cv2.imwrite("captura.png", frame)
                print("Frame salvo em captura.png")

            if key == ord(" "):
                print("Lendo texto do frame atual...")
                detections = reader.readtext(frame)
                last_result, texts = draw_ocr_result(
                    frame,
                    detections,
                    config.confidence_threshold,
                )

                if texts:
                    print("\nTexto detectado:")
                    for line in texts:
                        print(f"- {line}")
                    print()
                else:
                    print("Nenhum texto detectado com confianca suficiente.")

    finally:
        capture.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    try:
        run_app(OcrConfig())
    except RuntimeError as exc:
        print(f"Erro: {exc}")
        sys.exit(1)
