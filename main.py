from __future__ import annotations

<<<<<<< HEAD
import io
import json
import os
import socket
=======
import json
import os
>>>>>>> fb11a00 (Hotfix 2.0.1)
import subprocess
import sys
import threading
import time
import traceback
from pathlib import Path


APP_NAME = "TypeForge"
<<<<<<< HEAD
VERSION = "1.0.4"
=======
VERSION = "2.0.1"
>>>>>>> fb11a00 (Hotfix 2.0.1)


# ============================================================
# PATHS
# ============================================================

def resource_path(relative: str) -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / relative


ASSETS_DIR = resource_path("assets")
IDLE_IMAGE = ASSETS_DIR / "idle.png"
RUNNING_GIF = ASSETS_DIR / "running.gif"
ICON_PNG = ASSETS_DIR / "icon.png"
ICON_ICO = ASSETS_DIR / "icon.ico"

APP_DATA = Path(os.getenv("LOCALAPPDATA", str(Path.home()))) / APP_NAME
APP_DATA.mkdir(parents=True, exist_ok=True)

CONFIG_PATH = APP_DATA / "config.json"
CRASH_LOG = APP_DATA / "crash.log"


# ============================================================
# DEPENDENCIES
# Only used while running from source. Frozen builds already
# contain everything and never run pip in the background.
# ============================================================

RUNTIME_PACKAGES = {
<<<<<<< HEAD
    "flask": "flask",
=======
>>>>>>> fb11a00 (Hotfix 2.0.1)
    "pynput": "pynput",
    "PIL": "Pillow",
    "webview": "pywebview",
}


def prepare_environment() -> None:
    if getattr(sys, "frozen", False):
        return

    missing = []

    for import_name, package_name in RUNTIME_PACKAGES.items():
        try:
            __import__(import_name)
        except ImportError:
            missing.append(package_name)

    if not missing:
        return

    subprocess.check_call(
        [
            sys.executable,
            "-m",
            "pip",
            "install",
            "--disable-pip-version-check",
            "--quiet",
            *missing,
        ]
    )


prepare_environment()


<<<<<<< HEAD
from flask import Flask, jsonify, render_template_string, request
from PIL import Image, ImageEnhance, ImageFilter, ImageOps, ImageSequence, ImageStat
from pynput.keyboard import Controller as KeyboardController
from pynput.keyboard import Key, GlobalHotKeys
from pynput.mouse import Controller as MouseController
from werkzeug.serving import make_server
=======
from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps, ImageSequence, ImageStat
from pynput.keyboard import Controller as KeyboardController
from pynput.keyboard import Key, GlobalHotKeys
from pynput.mouse import Controller as MouseController
>>>>>>> fb11a00 (Hotfix 2.0.1)
import webview


# ============================================================
# CONFIG
# ============================================================

DEFAULT_CONFIG = {
    "delay": "3",
    "speed": "normal",
    "variation": "light",
    "newline": "enter",
}

SPEEDS = {
<<<<<<< HEAD
    "fast": 0.010,
    "normal": 0.028,
    "soft": 0.050,
}

=======
    "turbo": 0.0,
    "fast": 0.008,
    "normal": 0.024,
    "soft": 0.045,
}

TURBO_CHUNK_SIZE = 24
TURBO_CHUNK_GAP = 0.001

>>>>>>> fb11a00 (Hotfix 2.0.1)
VARIATIONS = {
    "off": 0.0,
    "light": 0.004,
    "natural": 0.010,
}


def load_config() -> dict:
    cfg = DEFAULT_CONFIG.copy()
    try:
        if CONFIG_PATH.exists():
            data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                cfg.update(data)
    except Exception:
        pass
    return cfg


def save_config(cfg: dict) -> None:
    try:
        CONFIG_PATH.write_text(
            json.dumps(cfg, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    except Exception:
        pass


# ============================================================
# ASCII ENGINE — HQ
# ============================================================

# Menos caracteres que a rampa antiga, mas escolhidos para criar diferenças
# de densidade mais visíveis em fontes monoespaçadas pequenas.
ASCII_RAMP = " .,:;irsXA253hMHGS#9B&@"


def _trim_uniform_border(image: Image.Image) -> Image.Image:
<<<<<<< HEAD
    """Recorta margens quase uniformes sem destruir a composição."""
=======
    """Recorta margens quase uniformes usando operações nativas do Pillow."""
>>>>>>> fb11a00 (Hotfix 2.0.1)
    rgb = image.convert("RGB")
    w, h = rgb.size

    if w < 8 or h < 8:
        return rgb

    corners = [
        rgb.getpixel((0, 0)),
        rgb.getpixel((w - 1, 0)),
        rgb.getpixel((0, h - 1)),
        rgb.getpixel((w - 1, h - 1)),
    ]
    bg = tuple(sum(c[i] for c in corners) // 4 for i in range(3))

<<<<<<< HEAD
    mask = Image.new("L", rgb.size, 0)
    src = rgb.load()
    out = mask.load()

    # Limite suficiente para ignorar pequenas variações de compressão/JPEG.
    for y in range(h):
        for x in range(w):
            r, g, b = src[x, y]
            distance = abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2])
            if distance > 34:
                out[x, y] = 255

    bbox = mask.getbbox()
=======
    background = Image.new("RGB", rgb.size, bg)
    diff = ImageChops.difference(rgb, background).convert("L")
    threshold = [0 if value <= 12 else 255 for value in range(256)]
    mask = diff.point(threshold)
    bbox = mask.getbbox()

>>>>>>> fb11a00 (Hotfix 2.0.1)
    if not bbox:
        return rgb

    left, top, right, bottom = bbox
<<<<<<< HEAD

=======
>>>>>>> fb11a00 (Hotfix 2.0.1)
    pad_x = max(2, int(w * 0.025))
    pad_y = max(2, int(h * 0.025))

    left = max(0, left - pad_x)
    top = max(0, top - pad_y)
    right = min(w, right + pad_x)
    bottom = min(h, bottom + pad_y)

    crop_area = max(1, (right - left) * (bottom - top))
    full_area = max(1, w * h)

<<<<<<< HEAD
    # Se o recorte for agressivo demais, é melhor preservar a imagem.
=======
>>>>>>> fb11a00 (Hotfix 2.0.1)
    if crop_area < full_area * 0.30:
        return rgb

    return rgb.crop((left, top, right, bottom))

<<<<<<< HEAD

=======
>>>>>>> fb11a00 (Hotfix 2.0.1)
def _should_invert(gray: Image.Image) -> bool:
    """
    Imagens com fundo branco geram uma parede de @@@@@ no terminal.
    Se a borda for claramente clara, inverte para manter fundo vazio.
    """
    w, h = gray.size
    if w < 4 or h < 4:
        return False

    samples = []
    step_x = max(1, w // 22)
    step_y = max(1, h // 22)

    for x in range(0, w, step_x):
        samples.append(gray.getpixel((x, 0)))
        samples.append(gray.getpixel((x, h - 1)))

    for y in range(0, h, step_y):
        samples.append(gray.getpixel((0, y)))
        samples.append(gray.getpixel((w - 1, y)))

    edge_mean = sum(samples) / max(1, len(samples))
    global_mean = ImageStat.Stat(gray).mean[0]

    return edge_mean >= 178 and edge_mean >= global_mean + 10


def _prepare_ascii_image(image: Image.Image, width: int) -> Image.Image:
    rgba = image.convert("RGBA")

    # Transparência combina com o fundo preto/roxo do TypeForge.
    black = Image.new("RGBA", rgba.size, (0, 0, 0, 255))
    rgb = Image.alpha_composite(black, rgba).convert("RGB")

    rgb = _trim_uniform_border(rgb)

    w, h = rgb.size
    if w <= 0 or h <= 0:
        return Image.new("L", (width, 10), 0)

    # Correção para proporção de glifo em Consolas/Cascadia Mono.
    output_h = max(10, int((h / w) * width * 0.49))

    rgb = rgb.resize(
        (width, output_h),
        Image.Resampling.LANCZOS,
    )

    gray = ImageOps.grayscale(rgb)

    if _should_invert(gray):
        gray = ImageOps.invert(gray)

    # Mais separação tonal sem esmagar completamente sombra e luz.
    gray = ImageOps.autocontrast(gray, cutoff=(0.4, 0.4))
    gray = ImageEnhance.Contrast(gray).enhance(1.14)
    gray = ImageEnhance.Brightness(gray).enhance(1.02)
    gray = gray.filter(
        ImageFilter.UnsharpMask(
            radius=1.0,
            percent=145,
            threshold=2,
        )
    )

    return gray


def _ordered_dither_offset(x: int, y: int) -> float:
    # Bayer 4x4. Muito mais estável em GIF que dithering por propagação de erro.
    matrix = (
        (0, 8, 2, 10),
        (12, 4, 14, 6),
        (3, 11, 1, 9),
        (15, 7, 13, 5),
    )
    return (matrix[y & 3][x & 3] / 15.0 - 0.5) * 12.0


<<<<<<< HEAD
def image_to_ascii(image: Image.Image, width: int = 92) -> str:
=======
def image_to_ascii(image: Image.Image, width: int = 78) -> str:
>>>>>>> fb11a00 (Hotfix 2.0.1)
    gray = _prepare_ascii_image(image, width)
    px = gray.load()
    last = len(ASCII_RAMP) - 1

    rows = []

    for y in range(gray.height):
        chars = []

        for x in range(gray.width):
            value = float(px[x, y]) + _ordered_dither_offset(x, y)
            value = max(0.0, min(255.0, value))

            # Gamma < 1 abre tons médios e recupera detalhes.
            normalized = (value / 255.0) ** 0.88
            index = max(0, min(last, int(normalized * last)))
            chars.append(ASCII_RAMP[index])

        rows.append("".join(chars).rstrip())

    populated = [row for row in rows if row.strip()]
    if not populated:
        return ""

    visual_width = max(len(row) for row in populated)

    return "\n".join(
        row.center(visual_width) if row.strip() else ""
        for row in rows
    ).strip("\n")


<<<<<<< HEAD
def load_idle_ascii(width: int = 92) -> str:
=======
def load_idle_ascii(width: int = 78) -> str:
>>>>>>> fb11a00 (Hotfix 2.0.1)
    if IDLE_IMAGE.exists():
        try:
            with Image.open(IDLE_IMAGE) as image:
                return image_to_ascii(image, width)
        except Exception:
            pass

    return r"""
 _______ __   __ _____  _______ _______  ______  ______ _______
    |     \_/   |____] |______ |______ |_____/ |  ____ |______
    |      |    |      |       |______ |    \_ |_____| |______

                      [ READY ]
""".strip("\n")


<<<<<<< HEAD
def load_running_ascii(width: int = 92, max_frames: int = 72):
=======
def load_running_ascii(width: int = 78, max_frames: int = 36):
>>>>>>> fb11a00 (Hotfix 2.0.1)
    frames: list[str] = []
    durations: list[int] = []

    if not RUNNING_GIF.exists():
        return [
            "[ TYPEFORGE ]\n\n       >>> TYPING\n\n       [██........]",
            "[ TYPEFORGE ]\n\n       >>> TYPING\n\n       [█████.....]",
            "[ TYPEFORGE ]\n\n       >>> TYPING\n\n       [████████..]",
        ], [105, 105, 105]

    try:
        with Image.open(RUNNING_GIF) as gif:
            total = max(1, getattr(gif, "n_frames", 1))

            if total > max_frames:
                wanted = {
                    round(i * (total - 1) / (max_frames - 1))
                    for i in range(max_frames)
                }
            else:
                wanted = set(range(total))

            for index, frame in enumerate(ImageSequence.Iterator(gif)):
                if index not in wanted:
                    continue

                frames.append(
                    image_to_ascii(frame.convert("RGBA"), width)
                )

                duration = int(frame.info.get("duration", 90))
                durations.append(max(45, min(duration, 220)))

    except Exception:
        return [], []

    return frames, durations


IDLE_ASCII = load_idle_ascii()
RUNNING_FRAMES, RUNNING_DURATIONS = load_running_ascii()

if not RUNNING_FRAMES:
    RUNNING_FRAMES = ["[ TYPEFORGE ]\n\n>>> TYPING"]
    RUNNING_DURATIONS = [100]


# ============================================================
# STATE / INPUT ENGINE
# ============================================================

keyboard = KeyboardController()
mouse = MouseController()

state_lock = threading.RLock()
stop_event = threading.Event()
pause_event = threading.Event()
pause_event.set()

typing_thread: threading.Thread | None = None

app_state = {
    "running": False,
    "paused": False,
    "progress": 0,
    "status": "ready",
    "processed": 0,
    "total": 0,
    "error": None,
}


def set_state(**changes):
    with state_lock:
        app_state.update(changes)


def state_snapshot():
    with state_lock:
        return dict(app_state)


def emergency_corner_active() -> bool:
    try:
        x, y = mouse.position
        return x <= 2 and y <= 2
    except Exception:
        return False


def stop_typing(reason: str = "stopped") -> None:
    stop_event.set()
    pause_event.set()

    with state_lock:
        if app_state["running"]:
            app_state["status"] = reason


def toggle_pause() -> None:
    with state_lock:
        if not app_state["running"]:
            return

        if app_state["paused"]:
            pause_event.set()
            app_state["paused"] = False
            app_state["status"] = "typing"
        else:
            pause_event.clear()
            app_state["paused"] = True
            app_state["status"] = "paused"


<<<<<<< HEAD
=======
def _wait_until_resumed_or_stopped() -> bool:
    while not pause_event.wait(timeout=0.12):
        if stop_event.is_set():
            return False
    return not stop_event.is_set()


def _send_special(char: str, newline: str) -> None:
    if char == "\n":
        if newline == "space":
            keyboard.type(" ")
        else:
            keyboard.press(Key.enter)
            keyboard.release(Key.enter)
    elif char == "\t":
        keyboard.press(Key.tab)
        keyboard.release(Key.tab)
    else:
        keyboard.type(char)


def _set_progress_if_changed(index: int, total: int, last_progress: int) -> int:
    progress = int(index * 100 / max(1, total))
    if progress != last_progress:
        set_state(processed=index, progress=progress)
    return progress


def _type_turbo(text: str, newline: str) -> bool:
    """Modo rápido: envia sequências comuns em pequenos blocos."""
    total = max(1, len(text))
    index = 0
    last_progress = -1

    while index < len(text):
        if stop_event.is_set():
            return False

        if not _wait_until_resumed_or_stopped():
            return False

        if emergency_corner_active():
            stop_event.set()
            set_state(running=False, paused=False, status="failsafe")
            return False

        char = text[index]

        try:
            if char in ("\n", "\t"):
                _send_special(char, newline)
                index += 1
            else:
                end = min(len(text), index + TURBO_CHUNK_SIZE)
                while end > index and any(c in ("\n", "\t") for c in text[index:end]):
                    end -= 1

                if end <= index:
                    _send_special(char, newline)
                    index += 1
                else:
                    keyboard.type(text[index:end])
                    index = end
        except Exception as exc:
            set_state(error=f"Trecho ignorado: {exc}")
            index += 1

        last_progress = _set_progress_if_changed(index, total, last_progress)

        if TURBO_CHUNK_GAP > 0 and stop_event.wait(TURBO_CHUNK_GAP):
            return False

    return True


>>>>>>> fb11a00 (Hotfix 2.0.1)
def type_text(text: str, speed_key: str, variation_key: str, delay: int, newline: str):
    import random

    global typing_thread

    try:
<<<<<<< HEAD
=======
        # Evita dois ENTERs em textos com quebra CRLF do Windows.
        text = text.replace("\r\n", "\n").replace("\r", "\n")

>>>>>>> fb11a00 (Hotfix 2.0.1)
        stop_event.clear()
        pause_event.set()

        set_state(
            running=True,
            paused=False,
            progress=0,
            status="countdown",
            processed=0,
            total=len(text),
            error=None,
        )

        for second in range(delay, 0, -1):
            if stop_event.is_set():
                set_state(running=False, paused=False, status="stopped")
                return

            set_state(status=f"target:{second}")
<<<<<<< HEAD
            time.sleep(1)

        base_delay = SPEEDS.get(speed_key, SPEEDS["normal"])
        variation = VARIATIONS.get(
            variation_key,
            VARIATIONS["light"],
        )

        total = max(1, len(text))
        set_state(status="typing")

        for index, char in enumerate(text, 1):
            if stop_event.is_set():
                set_state(running=False, paused=False, status="stopped")
                return

            while not pause_event.is_set():
                if stop_event.is_set():
                    set_state(running=False, paused=False, status="stopped")
                    return
                time.sleep(0.02)

            if emergency_corner_active():
                stop_event.set()
                set_state(
                    running=False,
                    paused=False,
                    status="failsafe",
                )
                return

            try:
                if char in ("\n", "\r"):
                    if newline == "space":
                        keyboard.type(" ")
                    else:
                        keyboard.press(Key.enter)
                        keyboard.release(Key.enter)
                elif char == "\t":
                    keyboard.press(Key.tab)
                    keyboard.release(Key.tab)
                else:
                    # Preserve the working Unicode behavior from the user's
                    # V7 base implementation.
                    keyboard.type(char)

            except Exception as exc:
                # A single unsupported glyph should not crash the entire job.
                set_state(error=f"Caractere ignorado: {exc}")

            progress = int(index * 100 / total)

            set_state(
                processed=index,
                progress=progress,
            )

            sleep_for = base_delay
            if variation:
                sleep_for += random.uniform(
                    -variation,
                    variation,
                )
            time.sleep(max(0.001, sleep_for))
=======
            if stop_event.wait(1.0):
                set_state(running=False, paused=False, status="stopped")
                return

        set_state(status="typing")

        if speed_key == "turbo":
            completed = _type_turbo(text, newline)
            if not completed:
                if state_snapshot().get("status") != "failsafe":
                    set_state(running=False, paused=False, status="stopped")
                return
        else:
            base_delay = SPEEDS.get(speed_key, SPEEDS["normal"])
            variation = VARIATIONS.get(variation_key, VARIATIONS["light"])
            rng = random.Random() if variation else None
            total = max(1, len(text))
            last_progress = -1

            for index, char in enumerate(text, 1):
                if stop_event.is_set():
                    set_state(running=False, paused=False, status="stopped")
                    return

                if not _wait_until_resumed_or_stopped():
                    set_state(running=False, paused=False, status="stopped")
                    return

                # Consultar o mouse em todo caractere gera chamadas nativas desnecessárias.
                if index == 1 or index % 16 == 0:
                    if emergency_corner_active():
                        stop_event.set()
                        set_state(running=False, paused=False, status="failsafe")
                        return

                try:
                    _send_special(char, newline)
                except Exception as exc:
                    set_state(error=f"Caractere ignorado: {exc}")

                last_progress = _set_progress_if_changed(index, total, last_progress)

                sleep_for = base_delay
                if rng is not None:
                    sleep_for += rng.uniform(-variation, variation)

                if stop_event.wait(max(0.001, sleep_for)):
                    set_state(running=False, paused=False, status="stopped")
                    return
>>>>>>> fb11a00 (Hotfix 2.0.1)

        set_state(
            running=False,
            paused=False,
            progress=100,
<<<<<<< HEAD
=======
            processed=len(text),
>>>>>>> fb11a00 (Hotfix 2.0.1)
            status="complete",
        )

    except Exception:
        details = traceback.format_exc()
        try:
            CRASH_LOG.write_text(details, encoding="utf-8")
        except Exception:
            pass

        set_state(
            running=False,
            paused=False,
            status="error",
            error="Falha durante a digitação.",
        )

    finally:
        pause_event.set()
        typing_thread = None


# ============================================================
<<<<<<< HEAD
# FLASK
# ============================================================

app = Flask(__name__)

=======
# PYWEBVIEW BRIDGE
# ============================================================

>>>>>>> fb11a00 (Hotfix 2.0.1)
HTML_INDEX = r"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<<<<<<< HEAD
<title>TypeForge</title>
<style>
:root{
    --bg:#050607;
    --cyan:#1ed9f2;
    --cyan-soft:#9df5ff;
    --cyan-dim:#47777d;
    --text:#d7f8fc;
    --warn:#ffe17a;
    --bad:#ff6683;
    --good:#75ffb6;
=======
<title>TypeForge 2.0.1</title>
<style>
:root{
    --bg:#070812;
    --accent:#616bff;
    --accent-soft:#bcc2ff;
    --accent-dim:#6f759a;
    --text:#f2f4ff;
    --muted:#8f94b2;
    --warn:#ffd76a;
    --bad:#ff748d;
    --good:#72e7ac;
>>>>>>> fb11a00 (Hotfix 2.0.1)
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:100%;height:100%;overflow:hidden;background:var(--bg)}
body{
    color:var(--text);
    font-family:"Cascadia Mono","Consolas","Courier New",monospace;
    background:
<<<<<<< HEAD
        radial-gradient(circle at 50% 34%,rgba(19,171,193,.055),transparent 34%),
        #050607;
=======
        radial-gradient(circle at 50% 30%,rgba(78,88,255,.11),transparent 36%),
        linear-gradient(135deg,#06070d 0%,#090b1c 55%,#11143b 100%);
>>>>>>> fb11a00 (Hotfix 2.0.1)
}
button,textarea{font:inherit}
button{border:0;outline:0}
.app{
    width:100%;
    height:100%;
    display:flex;
    flex-direction:column;
    padding:22px 38px 24px;
}
.stage{
    flex:1;
    min-height:0;
    display:flex;
    align-items:center;
    justify-content:center;
    overflow:hidden;
    padding:2px 0 16px;
}
#ascii{
    white-space:pre;
    text-align:center;
    user-select:none;
    max-width:100%;
    max-height:100%;
    overflow:hidden;
<<<<<<< HEAD
    color:var(--cyan);
=======
    color:var(--accent);
>>>>>>> fb11a00 (Hotfix 2.0.1)
    font-size:clamp(5px,.70vw,10.5px);
    line-height:.86;
    font-weight:700;
    text-shadow:
<<<<<<< HEAD
        0 0 7px rgba(30,217,242,.22),
        0 0 22px rgba(30,217,242,.055);
=======
        0 0 7px rgba(97,107,255,.22),
        0 0 22px rgba(97,107,255,.055);
>>>>>>> fb11a00 (Hotfix 2.0.1)
    filter:contrast(1.08);
}
.editor-area{
    width:min(900px,92vw);
    height:124px;
    margin:0 auto;
    position:relative;
}
.editor-mirror,#texto{
    position:absolute;
    inset:0;
    width:100%;
    height:100%;
    border:0;
    outline:0;
    resize:none;
    padding:13px 4px;
    font-size:14px;
    line-height:1.62;
    letter-spacing:.12px;
    white-space:pre-wrap;
    overflow-wrap:anywhere;
    word-break:break-word;
    overflow:auto;
    scrollbar-width:none;
}
.editor-mirror::-webkit-scrollbar,#texto::-webkit-scrollbar{display:none}
.editor-mirror{
    pointer-events:none;
<<<<<<< HEAD
    color:#bff3f8;
=======
    color:#edf0ff;
>>>>>>> fb11a00 (Hotfix 2.0.1)
    background:transparent;
}
#texto{
    z-index:2;
    background:transparent;
    color:transparent;
    -webkit-text-fill-color:transparent;
<<<<<<< HEAD
    caret-color:var(--cyan-soft);
}
#texto::selection{background:rgba(30,217,242,.20)}
.placeholder{color:#355b61}
=======
    caret-color:var(--accent-soft);
}
#texto::selection{background:rgba(97,107,255,.20)}
.placeholder{color:#747994}
>>>>>>> fb11a00 (Hotfix 2.0.1)
.typed-char{
    display:inline;
    animation:typeIn 155ms cubic-bezier(.2,.8,.2,1);
}
@keyframes typeIn{
    0%{
        opacity:0;
        filter:blur(2px);
<<<<<<< HEAD
        text-shadow:0 0 14px rgba(30,217,242,.8);
=======
        text-shadow:0 0 14px rgba(97,107,255,.8);
>>>>>>> fb11a00 (Hotfix 2.0.1)
        transform:translateY(2px);
    }
    55%{
        opacity:1;
        filter:blur(0);
<<<<<<< HEAD
        text-shadow:0 0 9px rgba(30,217,242,.55);
=======
        text-shadow:0 0 9px rgba(97,107,255,.55);
>>>>>>> fb11a00 (Hotfix 2.0.1)
    }
    100%{
        opacity:1;
        text-shadow:none;
        transform:translateY(0);
    }
}
.controls{
    width:min(980px,94vw);
    margin:8px auto 0;
    display:flex;
    align-items:center;
    justify-content:center;
    flex-wrap:wrap;
    gap:17px;
}
<<<<<<< HEAD
=======
.choice-wrap{
    display:flex;
    align-items:center;
    gap:8px;
}
.choice-label{
    color:var(--muted);
    font-size:8px;
    font-weight:700;
    letter-spacing:.65px;
    text-transform:uppercase;
    user-select:none;
}
>>>>>>> fb11a00 (Hotfix 2.0.1)
.choice-group{
    display:flex;
    align-items:center;
    gap:9px;
}
.choice{
    background:transparent;
<<<<<<< HEAD
    color:#426d73;
=======
    color:#727895;
>>>>>>> fb11a00 (Hotfix 2.0.1)
    padding:7px 3px;
    cursor:pointer;
    font-size:9px;
    font-weight:700;
    letter-spacing:.75px;
    transition:color 120ms ease,text-shadow 120ms ease,transform 120ms ease;
}
<<<<<<< HEAD
.choice:hover{color:#9beff8}
.choice.active{
    color:var(--cyan);
    text-shadow:0 0 9px rgba(30,217,242,.24);
}
.separator{
    color:#17373c;
=======
.choice:hover{color:#c9ceff}
.choice.active{
    color:var(--accent);
    text-shadow:0 0 9px rgba(97,107,255,.24);
}
.separator{
    color:#3a3f5f;
>>>>>>> fb11a00 (Hotfix 2.0.1)
    font-size:9px;
    user-select:none;
}
.actions{
    display:flex;
    align-items:center;
    gap:9px;
    margin-left:10px;
}
.action{
    background:transparent;
    cursor:pointer;
    padding:9px 10px;
<<<<<<< HEAD
    color:#71979c;
=======
    color:#9da2bd;
>>>>>>> fb11a00 (Hotfix 2.0.1)
    font-size:11px;
    font-weight:800;
    letter-spacing:1px;
    transition:color 120ms ease,transform 120ms ease,text-shadow 120ms ease;
}
.action:hover:not(:disabled){
<<<<<<< HEAD
    color:#d4fbff;
    transform:translateY(-1px);
}
.action.run{
    color:var(--cyan-soft);
    text-shadow:0 0 9px rgba(30,217,242,.14);
=======
    color:#ffffff;
    transform:translateY(-1px);
}
.action.run{
    color:var(--accent-soft);
    text-shadow:0 0 9px rgba(97,107,255,.14);
>>>>>>> fb11a00 (Hotfix 2.0.1)
}
.action.stop{color:#c06a7c}
.action.stop:hover:not(:disabled){color:var(--bad)}
.action:disabled{opacity:.22;cursor:default}
.state-dot{
    width:5px;
    height:5px;
    border-radius:50%;
    background:var(--good);
    box-shadow:0 0 8px currentColor;
    margin-left:6px;
}
.progress-line{
    width:min(900px,92vw);
    height:1px;
    margin:14px auto 0;
<<<<<<< HEAD
    background:#10272b;
=======
    background:#242844;
>>>>>>> fb11a00 (Hotfix 2.0.1)
    overflow:hidden;
}
.progress-line>div{
    height:100%;
    width:0%;
<<<<<<< HEAD
    background:var(--cyan);
    box-shadow:0 0 10px rgba(30,217,242,.45);
    transition:width 100ms linear;
}
=======
    background:var(--accent);
    box-shadow:0 0 10px rgba(97,107,255,.45);
    transition:width 100ms linear;
}
.mode-hint{
    width:min(900px,92vw);
    min-height:16px;
    margin:7px auto 0;
    text-align:center;
    color:#777d9d;
    font-size:8px;
    letter-spacing:.35px;
}
>>>>>>> fb11a00 (Hotfix 2.0.1)
@media(max-height:700px){
    .app{padding-top:13px;padding-bottom:15px}
    .editor-area{height:96px}
    .stage{padding-bottom:7px}
    .controls{margin-top:3px;gap:12px}
}
</style>
</head>
<body>
<div class="app">

    <main class="stage">
        <pre id="ascii"></pre>
    </main>

    <section class="editor-area">
        <div class="editor-mirror" id="mirror">
            <span class="placeholder">digite ou cole o texto...</span>
        </div>
        <textarea
            id="texto"
            spellcheck="false"
            autocomplete="off"
            autocapitalize="off"
        ></textarea>
    </section>

    <div class="controls">
<<<<<<< HEAD
        <div class="choice-group" data-setting="delay">
            <button class="choice" data-value="1">1S</button>
            <button class="choice active" data-value="3">3S</button>
            <button class="choice" data-value="5">5S</button>
=======
        <div class="choice-wrap">
            <span class="choice-label">Início</span>
            <div class="choice-group" data-setting="delay">
                <button class="choice" data-value="1">1S</button>
                <button class="choice active" data-value="3">3S</button>
                <button class="choice" data-value="5">5S</button>
            </div>
>>>>>>> fb11a00 (Hotfix 2.0.1)
        </div>

        <span class="separator">/</span>

<<<<<<< HEAD
        <div class="choice-group" data-setting="speed">
            <button class="choice" data-value="fast">RÁPIDO</button>
            <button class="choice active" data-value="normal">NORMAL</button>
            <button class="choice" data-value="soft">SUAVE</button>
=======
        <div class="choice-wrap">
            <span class="choice-label">Velocidade</span>
            <div class="choice-group" data-setting="speed">
                <button class="choice" data-value="turbo" title="Envio em blocos para máxima velocidade">TURBO</button>
                <button class="choice" data-value="fast">RÁPIDO</button>
                <button class="choice active" data-value="normal">NORMAL</button>
                <button class="choice" data-value="soft">SUAVE</button>
            </div>
>>>>>>> fb11a00 (Hotfix 2.0.1)
        </div>

        <span class="separator">/</span>

<<<<<<< HEAD
        <div class="choice-group" data-setting="variation">
            <button class="choice" data-value="off">FIXO</button>
            <button class="choice active" data-value="light">LEVE</button>
            <button class="choice" data-value="natural">NATURAL</button>
=======
        <div class="choice-wrap">
            <span class="choice-label">Ritmo</span>
            <div class="choice-group" data-setting="variation">
                <button class="choice" data-value="off">FIXO</button>
                <button class="choice active" data-value="light">LEVE</button>
                <button class="choice" data-value="natural">NATURAL</button>
            </div>
>>>>>>> fb11a00 (Hotfix 2.0.1)
        </div>

        <span class="separator">/</span>

<<<<<<< HEAD
        <div class="choice-group" data-setting="newline">
            <button class="choice active" data-value="enter">ENTER</button>
            <button class="choice" data-value="space">ESPAÇO</button>
        </div>

        <div class="actions">
            <button class="action run" id="run">▶ RUN</button>
            <button class="action" id="pause" disabled>Ⅱ PAUSE</button>
            <button class="action stop" id="stop" disabled>■ STOP</button>
=======
        <div class="choice-wrap">
            <span class="choice-label">Quebra</span>
            <div class="choice-group" data-setting="newline">
                <button class="choice active" data-value="enter">ENTER</button>
                <button class="choice" data-value="space">ESPAÇO</button>
            </div>
        </div>

        <div class="actions">
            <button class="action run" id="run">▶ INICIAR</button>
            <button class="action" id="pause" disabled>Ⅱ PAUSAR</button>
            <button class="action stop" id="stop" disabled>■ PARAR</button>
>>>>>>> fb11a00 (Hotfix 2.0.1)
            <span class="state-dot" id="stateDot"></span>
        </div>
    </div>

<<<<<<< HEAD
=======
    <div class="mode-hint" id="modeHint"></div>

>>>>>>> fb11a00 (Hotfix 2.0.1)
    <div class="progress-line">
        <div id="progressBar"></div>
    </div>
</div>

<script>
<<<<<<< HEAD
const asciiIdle={{ idle_ascii|tojson }};
const asciiFrames={{ running_frames|tojson }};
const asciiDurations={{ running_durations|tojson }};
const initialConfig={{ config|tojson }};
=======
const asciiIdle=__IDLE_ASCII__;
const asciiFrames=__RUNNING_FRAMES__;
const asciiDurations=__RUNNING_DURATIONS__;
const initialConfig=__CONFIG__;
>>>>>>> fb11a00 (Hotfix 2.0.1)

const state={
    delay:String(initialConfig.delay||"3"),
    speed:initialConfig.speed||"normal",
    variation:initialConfig.variation||"light",
    newline:initialConfig.newline||"enter",
};

const ascii=document.getElementById("ascii");
const textarea=document.getElementById("texto");
const mirror=document.getElementById("mirror");
const runBtn=document.getElementById("run");
const pauseBtn=document.getElementById("pause");
const stopBtn=document.getElementById("stop");
const stateDot=document.getElementById("stateDot");
const progressBar=document.getElementById("progressBar");
<<<<<<< HEAD
=======
const modeHint=document.getElementById("modeHint");
>>>>>>> fb11a00 (Hotfix 2.0.1)

let frameTimer=null;
let frameIndex=0;
let lastRunning=false;
<<<<<<< HEAD
let previousText="";
=======
let lastPaused=false;
let previousText="";
let apiReady=false;
>>>>>>> fb11a00 (Hotfix 2.0.1)

ascii.textContent=asciiIdle;

function escapeHtml(value){
    return value
        .replaceAll("&","&amp;")
        .replaceAll("<","&lt;")
        .replaceAll(">","&gt;");
}

function renderMirror(animateCount=0){
    const value=textarea.value;

    if(!value){
        mirror.innerHTML='<span class="placeholder">digite ou cole o texto...</span>';
        previousText="";
        return;
    }

    const count=Math.max(0,Math.min(animateCount,value.length));
    const stable=value.slice(0,value.length-count);
    const animated=value.slice(value.length-count);

    let html=escapeHtml(stable);

    for(const char of animated){
        if(char==="\n"){
            html+="\n";
        }else if(char==="\t"){
            html+="    ";
        }else{
            html+=`<span class="typed-char">${escapeHtml(char)}</span>`;
        }
    }

    mirror.innerHTML=html;
    mirror.scrollTop=textarea.scrollTop;
    mirror.scrollLeft=textarea.scrollLeft;
    previousText=value;
}

textarea.addEventListener("input",()=>{
    const value=textarea.value;
    let animateCount=0;

    if(value.length>previousText.length&&value.startsWith(previousText)){
        animateCount=Math.min(value.length-previousText.length,18);
    }

    renderMirror(animateCount);
});

textarea.addEventListener("scroll",()=>{
    mirror.scrollTop=textarea.scrollTop;
    mirror.scrollLeft=textarea.scrollLeft;
});

function setChoice(setting,value){
    state[setting]=String(value);
    const group=document.querySelector(`[data-setting="${setting}"]`);
    if(!group)return;

    group.querySelectorAll(".choice").forEach(button=>{
        button.classList.toggle(
            "active",
            button.dataset.value===String(value)
        );
    });
}

document.querySelectorAll(".choice-group").forEach(group=>{
    group.querySelectorAll(".choice").forEach(button=>{
        button.addEventListener("click",()=>{
            setChoice(group.dataset.setting,button.dataset.value);
<<<<<<< HEAD
=======
            if(group.dataset.setting==="speed"&&button.dataset.value==="turbo"){
                setChoice("variation","off");
            }
            updateModeHint();
>>>>>>> fb11a00 (Hotfix 2.0.1)
        });
    });
});

Object.entries(state).forEach(([key,value])=>setChoice(key,value));
<<<<<<< HEAD
=======
if(state.speed==="turbo")setChoice("variation","off");

function updateModeHint(){
    modeHint.textContent=state.speed==="turbo"
        ? "TURBO: envia o texto em blocos curtos para máxima velocidade. Use RÁPIDO se o campo perder caracteres."
        : "F8 pausa/retoma · Esc para · Ctrl+Enter inicia";
}
updateModeHint();
>>>>>>> fb11a00 (Hotfix 2.0.1)

function stopAnimation(){
    if(frameTimer){
        clearTimeout(frameTimer);
        frameTimer=null;
    }
}

function animateRunning(){
    stopAnimation();

    if(!asciiFrames.length){
        ascii.textContent=asciiIdle;
        return;
    }

    frameIndex=0;

    const tick=()=>{
        ascii.textContent=asciiFrames[frameIndex%asciiFrames.length];
        const duration=asciiDurations[frameIndex%asciiDurations.length]||90;
        frameIndex++;
        frameTimer=setTimeout(tick,duration);
    };

    tick();
}

function updateButtons(s){
    runBtn.disabled=!!s.running;
    pauseBtn.disabled=!s.running;
    stopBtn.disabled=!s.running;
<<<<<<< HEAD
    pauseBtn.textContent=s.paused?"▶ RESUME":"Ⅱ PAUSE";
=======
    pauseBtn.textContent=s.paused?"▶ CONTINUAR":"Ⅱ PAUSAR";
>>>>>>> fb11a00 (Hotfix 2.0.1)
}

function setDot(status){
    if(status==="paused"){
        stateDot.style.background="var(--warn)";
        stateDot.style.color="var(--warn)";
        return;
    }

    if(["error","stopped","failsafe"].includes(status)){
        stateDot.style.background="var(--bad)";
        stateDot.style.color="var(--bad)";
        return;
    }

    if(status==="typing"||String(status).startsWith("target:")){
<<<<<<< HEAD
        stateDot.style.background="var(--cyan)";
        stateDot.style.color="var(--cyan)";
=======
        stateDot.style.background="var(--accent)";
        stateDot.style.color="var(--accent)";
>>>>>>> fb11a00 (Hotfix 2.0.1)
        return;
    }

    stateDot.style.background="var(--good)";
    stateDot.style.color="var(--good)";
}

async function start(){
<<<<<<< HEAD
=======
    if(!apiReady)return;
>>>>>>> fb11a00 (Hotfix 2.0.1)
    if(!textarea.value.trim()){
        setDot("error");
        textarea.focus();
        return;
    }

<<<<<<< HEAD
    await fetch("/api/start",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({
            text:textarea.value,
            delay:state.delay,
            speed:state.speed,
            variation:state.variation,
            newline:state.newline,
        })
=======
    await window.pywebview.api.start({
        text:textarea.value,
        delay:state.delay,
        speed:state.speed,
        variation:state.variation,
        newline:state.newline,
>>>>>>> fb11a00 (Hotfix 2.0.1)
    });
}

async function pauseResume(){
<<<<<<< HEAD
    await fetch("/api/pause",{method:"POST"});
}

async function stop(){
    await fetch("/api/stop",{method:"POST"});
=======
    if(apiReady)await window.pywebview.api.pause();
}

async function stop(){
    if(apiReady)await window.pywebview.api.stop();
>>>>>>> fb11a00 (Hotfix 2.0.1)
}

runBtn.addEventListener("click",start);
pauseBtn.addEventListener("click",pauseResume);
stopBtn.addEventListener("click",stop);

window.addEventListener("keydown",event=>{
    if(event.ctrlKey&&event.key==="Enter"){
        event.preventDefault();
        start();
    }
});

async function poll(){
<<<<<<< HEAD
    try{
        const response=await fetch("/api/state",{cache:"no-store"});
        const s=await response.json();
=======
    if(!apiReady)return;
    try{
        const s=await window.pywebview.api.state();
>>>>>>> fb11a00 (Hotfix 2.0.1)

        updateButtons(s);
        setDot(String(s.status||"ready"));
        progressBar.style.width=`${Number(s.progress||0)}%`;

<<<<<<< HEAD
        if(s.running&&!lastRunning){
            animateRunning();
        }

=======
        if(s.running&&!s.paused&&(!lastRunning||lastPaused)){
            animateRunning();
        }

        if(s.running&&s.paused&&!lastPaused){
            stopAnimation();
        }

>>>>>>> fb11a00 (Hotfix 2.0.1)
        if(!s.running&&lastRunning){
            stopAnimation();
            ascii.textContent=asciiIdle;
        }

        lastRunning=!!s.running;
<<<<<<< HEAD
=======
        lastPaused=!!s.paused;

        setTimeout(poll,s.running?(s.paused?420:180):700);
        return;
>>>>>>> fb11a00 (Hotfix 2.0.1)
    }catch(_error){
        setDot("error");
    }

<<<<<<< HEAD
    setTimeout(poll,120);
}

renderMirror();
poll();
=======
    setTimeout(poll,900);
}

renderMirror();
window.addEventListener("pywebviewready",()=>{
    apiReady=true;
    poll();
});
>>>>>>> fb11a00 (Hotfix 2.0.1)
</script>
</body>
</html>
"""


<<<<<<< HEAD
@app.get("/favicon.ico")
def favicon():
    from flask import send_file
    if ICON_PNG.exists():
        return send_file(ICON_PNG, mimetype="image/png")
    return ("", 204)

@app.get("/")
def home():
    return render_template_string(
        HTML_INDEX,
        idle_ascii=IDLE_ASCII,
        running_frames=RUNNING_FRAMES,
        running_durations=RUNNING_DURATIONS,
        config=load_config(),
    )


@app.post("/api/start")
def api_start():
    global typing_thread

    payload = request.get_json(silent=True) or {}
    text = str(payload.get("text", ""))

    if not text:
        return jsonify({"error": "empty"}), 400

    with state_lock:
        if app_state["running"]:
            return jsonify({"error": "busy"}), 409

    delay_raw = str(payload.get("delay", "3"))
    try:
        delay = int(delay_raw)
    except ValueError:
        delay = 3

    delay = max(0, min(delay, 10))

    speed = str(payload.get("speed", "normal"))
    variation = str(payload.get("variation", "light"))
    newline = str(payload.get("newline", "enter"))

    save_config({
        "delay": str(delay),
        "speed": speed,
        "variation": variation,
        "newline": newline,
    })

    typing_thread = threading.Thread(
        target=type_text,
        args=(text, speed, variation, delay, newline),
        daemon=True,
        name="TypeForgeTyping",
    )
    typing_thread.start()

    return jsonify({"status": "started"})


@app.post("/api/pause")
def api_pause():
    toggle_pause()
    return jsonify(state_snapshot())


@app.post("/api/stop")
def api_stop():
    stop_typing("stopped")
    return jsonify({"status": "stopping"})


@app.get("/api/state")
def api_state():
    return jsonify(state_snapshot())


# ============================================================
# LOCAL SERVER / HOTKEYS / WINDOW
# ============================================================

class LocalServer:
    def __init__(self):
        self.server = make_server(
            "127.0.0.1",
            0,
            app,
            threaded=True,
        )
        self.port = self.server.server_port
        self.thread = threading.Thread(
            target=self.server.serve_forever,
            daemon=True,
            name="TypeForgeFlask",
        )

    def start(self):
        self.thread.start()

    def stop(self):
        try:
            self.server.shutdown()
        except Exception:
            pass

        if self.thread.is_alive():
            self.thread.join(timeout=1.0)


=======

def build_html() -> str:
    return (
        HTML_INDEX
        .replace("__IDLE_ASCII__", json.dumps(IDLE_ASCII, ensure_ascii=False))
        .replace("__RUNNING_FRAMES__", json.dumps(RUNNING_FRAMES, ensure_ascii=False))
        .replace("__RUNNING_DURATIONS__", json.dumps(RUNNING_DURATIONS))
        .replace("__CONFIG__", json.dumps(load_config(), ensure_ascii=False))
    )


class DesktopApi:
    def start(self, payload=None):
        global typing_thread

        payload = payload if isinstance(payload, dict) else {}
        text = str(payload.get("text", ""))

        if not text:
            return {"error": "empty"}

        with state_lock:
            if app_state["running"]:
                return {"error": "busy"}

        try:
            delay = int(str(payload.get("delay", "3")))
        except ValueError:
            delay = 3

        delay = max(0, min(delay, 10))
        speed = str(payload.get("speed", "normal"))
        variation = str(payload.get("variation", "light"))
        newline = str(payload.get("newline", "enter"))

        if speed not in SPEEDS:
            speed = "normal"
        if variation not in VARIATIONS:
            variation = "light"
        if newline not in ("enter", "space"):
            newline = "enter"

        if speed == "turbo":
            variation = "off"

        save_config({
            "delay": str(delay),
            "speed": speed,
            "variation": variation,
            "newline": newline,
        })

        typing_thread = threading.Thread(
            target=type_text,
            args=(text, speed, variation, delay, newline),
            daemon=True,
            name="TypeForgeTyping",
        )
        typing_thread.start()

        return {"status": "started"}

    def pause(self):
        toggle_pause()
        return state_snapshot()

    def stop(self):
        stop_typing("stopped")
        return {"status": "stopping"}

    def state(self):
        return state_snapshot()


# ============================================================
# HOTKEYS / WINDOW
# ============================================================

>>>>>>> fb11a00 (Hotfix 2.0.1)
hotkeys: GlobalHotKeys | None = None


def start_hotkeys():
    global hotkeys

    def stop():
        stop_typing("stopped")

    hotkeys = GlobalHotKeys({
        "<f8>": toggle_pause,
        "<esc>": stop,
        "<ctrl>+<shift>+x": stop,
    })
    hotkeys.start()


def stop_hotkeys():
    global hotkeys
    if hotkeys is not None:
        try:
            hotkeys.stop()
        except Exception:
            pass
        hotkeys = None


<<<<<<< HEAD
def clean_shutdown(server: LocalServer | None = None):
=======
def clean_shutdown():
>>>>>>> fb11a00 (Hotfix 2.0.1)
    stop_typing("stopped")
    stop_hotkeys()

    global typing_thread

    if typing_thread is not None and typing_thread.is_alive():
        typing_thread.join(timeout=0.8)

<<<<<<< HEAD
    if server is not None:
        server.stop()
=======
>>>>>>> fb11a00 (Hotfix 2.0.1)


def self_test() -> int:
    checks = [
<<<<<<< HEAD
        ("Flask", app is not None),
=======
        ("Desktop API", DesktopApi is not None),
>>>>>>> fb11a00 (Hotfix 2.0.1)
        ("Pillow", Image is not None),
        ("pynput", keyboard is not None),
        ("ASCII idle", bool(IDLE_ASCII)),
        ("ASCII running", bool(RUNNING_FRAMES)),
    ]

    failed = [name for name, ok in checks if not ok]

    if failed:
        print("SELF_TEST_FAIL:", ", ".join(failed))
        return 1

    print("SELF_TEST_OK")
    return 0


def main():
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())

<<<<<<< HEAD
    server = None

    try:
        server = LocalServer()
        server.start()
        start_hotkeys()

        url = f"http://127.0.0.1:{server.port}"

        window = webview.create_window(
            title=f"{APP_NAME} {VERSION}",
            url=url,
            width=1080,
            height=760,
            min_size=(880, 620),
=======
    try:
        start_hotkeys()
        api = DesktopApi()

        webview.create_window(
            title=f"{APP_NAME} {VERSION}",
            html=build_html(),
            js_api=api,
            width=1040,
            height=720,
            min_size=(820, 580),
>>>>>>> fb11a00 (Hotfix 2.0.1)
            resizable=True,
            fullscreen=False,
            text_select=True,
        )

        webview.start(
            debug=False,
            private_mode=True,
        )

    except Exception:
        details = traceback.format_exc()

        try:
            CRASH_LOG.write_text(details, encoding="utf-8")
        except Exception:
            pass

        if os.name == "nt":
            try:
                ctypes = __import__("ctypes")
                ctypes.windll.user32.MessageBoxW(
                    0,
                    "O TypeForge não conseguiu iniciar.\n\n"
                    f"Log: {CRASH_LOG}",
                    APP_NAME,
                    0x10,
                )
            except Exception:
                pass

        raise

    finally:
<<<<<<< HEAD
        clean_shutdown(server)
=======
        clean_shutdown()
>>>>>>> fb11a00 (Hotfix 2.0.1)


if __name__ == "__main__":
    main()
