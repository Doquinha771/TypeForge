from __future__ import annotations

import logging
import threading
import time
from dataclasses import dataclass

from flask import Flask, jsonify, render_template_string, request


APP_NAME = "TypeForge"
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 5000
START_DELAY_SECONDS = 5
MAX_TEXT_LENGTH = 20_000


@dataclass(frozen=True)
class SpeedProfile:
    label: str
    delay: float


SPEEDS = {
    "precisa": SpeedProfile("Precisa", 0.08),
    "normal": SpeedProfile("Normal", 0.03),
    "rapida": SpeedProfile("Rapida", 0.006),
}

HTML_INDEX = """
<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TypeForge</title>
<style>
:root {
  color-scheme: light;
  --bg: #f7f7f4;
  --panel: #ffffff;
  --text: #171717;
  --muted: #6b6b65;
  --line: #d9d9d2;
  --accent: #1f7a4d;
  --accent-dark: #145c39;
  --danger: #b1432f;
  --wait: #8a641d;
}

* {
  box-sizing: border-box;
}

html,
body {
  min-height: 100%;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  letter-spacing: 0;
}

button,
select,
textarea {
  font: inherit;
}

.app {
  width: min(980px, calc(100vw - 32px));
  min-height: 100vh;
  margin: 0 auto;
  display: grid;
  grid-template-rows: auto 1fr auto;
  gap: 20px;
  padding: 28px 0;
}

.topbar,
.meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}

.mark {
  width: 18px;
  height: 18px;
  border: 2px solid var(--text);
  background: var(--accent);
}

h1 {
  margin: 0;
  font-size: 20px;
  line-height: 1.2;
}

.tagline,
.hint,
.counter {
  margin: 0;
  color: var(--muted);
  font-size: 13px;
  line-height: 1.45;
}

.workspace {
  display: grid;
  grid-template-rows: 1fr auto auto;
  min-height: 0;
  border: 1px solid var(--line);
  background: var(--panel);
}

textarea {
  width: 100%;
  min-height: 52vh;
  resize: none;
  border: 0;
  border-bottom: 1px solid var(--line);
  padding: 22px;
  color: var(--text);
  background: transparent;
  font-family: "Cascadia Mono", "SFMono-Regular", Consolas, monospace;
  font-size: 15px;
  line-height: 1.65;
  outline: none;
}

textarea::placeholder {
  color: #9b9b93;
}

textarea:focus {
  box-shadow: inset 0 0 0 2px rgba(31, 122, 77, 0.2);
}

.controls {
  display: grid;
  grid-template-columns: minmax(160px, 240px) 1fr auto;
  gap: 12px;
  align-items: center;
  padding: 14px;
}

select {
  width: 100%;
  min-height: 44px;
  border: 1px solid var(--line);
  border-radius: 6px;
  background: #fbfbf8;
  color: var(--text);
  padding: 0 12px;
}

button {
  min-height: 44px;
  border: 0;
  border-radius: 6px;
  background: var(--accent);
  color: #fff;
  padding: 0 22px;
  font-weight: 700;
  cursor: pointer;
}

button:hover {
  background: var(--accent-dark);
}

button:disabled {
  cursor: wait;
  opacity: 0.58;
}

.status {
  min-height: 42px;
  border-top: 1px solid var(--line);
  padding: 12px 14px;
  color: var(--muted);
  font-size: 13px;
}

.status[data-state="ok"] {
  color: var(--accent-dark);
}

.status[data-state="wait"] {
  color: var(--wait);
}

.status[data-state="error"] {
  color: var(--danger);
}

.footer {
  color: var(--muted);
  font-size: 12px;
}

@media (max-width: 720px) {
  .app {
    width: min(100vw - 20px, 980px);
    gap: 14px;
    padding: 16px 0;
  }

  .topbar,
  .meta {
    align-items: flex-start;
    flex-direction: column;
  }

  .controls {
    grid-template-columns: 1fr;
  }

  textarea {
    min-height: 48vh;
    padding: 16px;
  }
}
</style>
</head>
<body>
<main class="app">
  <header class="topbar">
    <div class="brand">
      <span class="mark" aria-hidden="true"></span>
      <h1>TypeForge</h1>
    </div>
    <p class="tagline">Digitacao local para textos que precisam atravessar layouts e Unicode.</p>
  </header>

  <section class="workspace" aria-label="Ferramenta TypeForge">
    <textarea id="text" maxlength="{{ max_text_length }}" spellcheck="false" placeholder="Cole ou digite o texto aqui."></textarea>

    <div class="controls">
      <label>
        <span class="hint">Velocidade</span>
        <select id="speed">
          {% for value, profile in speeds.items() %}
          <option value="{{ value }}" {% if value == "normal" %}selected{% endif %}>{{ profile.label }}</option>
          {% endfor %}
        </select>
      </label>
      <p class="hint">Depois de iniciar, foque a janela de destino em {{ start_delay }} segundos. Canto superior esquerdo interrompe.</p>
      <button id="start" type="button">Iniciar</button>
    </div>

    <div id="status" class="status" data-state="idle">Pronto.</div>
  </section>

  <footer class="meta">
    <span class="counter" id="counter">0 / {{ max_text_length }}</span>
    <span class="footer">Localhost somente. Nenhum texto e enviado para fora.</span>
  </footer>
</main>

<script>
const text = document.getElementById("text");
const speed = document.getElementById("speed");
const start = document.getElementById("start");
const status = document.getElementById("status");
const counter = document.getElementById("counter");
const maxLength = Number(text.getAttribute("maxlength"));

function setStatus(message, state = "idle") {
  status.textContent = message;
  status.dataset.state = state;
}

function updateCounter() {
  counter.textContent = `${text.value.length} / ${maxLength}`;
}

async function startTyping() {
  const payload = {
    text: text.value,
    speed: speed.value,
  };

  if (!payload.text.trim()) {
    setStatus("Digite um texto antes de iniciar.", "error");
    text.focus();
    return;
  }

  start.disabled = true;
  setStatus("Preparando digitacao...", "wait");

  try {
    const response = await fetch("/api/type", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || "Falha ao iniciar.");
    }

    let remaining = result.start_delay;
    setStatus(`Foque a janela de destino. Inicio em ${remaining}s.`, "wait");

    const countdown = window.setInterval(() => {
      remaining -= 1;
      if (remaining > 0) {
        setStatus(`Foque a janela de destino. Inicio em ${remaining}s.`, "wait");
        return;
      }

      window.clearInterval(countdown);
      setStatus(`Digitando ${result.characters} caracteres...`, "ok");
    }, 1000);

    window.setTimeout(() => {
      start.disabled = false;
      setStatus("Solicitacao enviada.", "ok");
    }, Math.max(1200, (result.start_delay + result.estimated_seconds) * 1000));
  } catch (error) {
    start.disabled = false;
    setStatus(error.message, "error");
  }
}

text.addEventListener("input", updateCounter);
start.addEventListener("click", startTyping);
updateCounter();
</script>
</body>
</html>
"""


def type_text(text: str, speed: str) -> None:
    import pyautogui
    from pynput.keyboard import Controller, Key

    keyboard = Controller()
    time.sleep(START_DELAY_SECONDS)
    delay = SPEEDS.get(speed, SPEEDS["normal"]).delay

    for character in text:
        x, y = pyautogui.position()
        if x <= 2 and y <= 2:
            print("TypeForge interrompido pelo canto superior esquerdo.")
            break

        try:
            if character in {"\n", "\r"}:
                keyboard.press(Key.enter)
                keyboard.release(Key.enter)
            else:
                keyboard.type(character)
            time.sleep(delay)
        except Exception as exc:
            print(f"Falha ao digitar {character!r}: {exc}")


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def index():
        return render_template_string(
            HTML_INDEX,
            max_text_length=MAX_TEXT_LENGTH,
            speeds=SPEEDS,
            start_delay=START_DELAY_SECONDS,
        )

    @app.post("/api/type")
    def api_type():
        payload = request.get_json(silent=True) or {}
        text = str(payload.get("text", ""))
        speed = str(payload.get("speed", "normal"))

        if not text.strip():
            return jsonify({"error": "Texto vazio."}), 400

        if len(text) > MAX_TEXT_LENGTH:
            return jsonify({"error": f"Texto acima do limite de {MAX_TEXT_LENGTH} caracteres."}), 400

        if speed not in SPEEDS:
            return jsonify({"error": "Velocidade invalida."}), 400

        estimated_seconds = round(len(text) * SPEEDS[speed].delay, 1)
        thread = threading.Thread(target=type_text, args=(text, speed), daemon=True)
        thread.start()

        return jsonify(
            {
                "status": "queued",
                "characters": len(text),
                "speed": speed,
                "start_delay": START_DELAY_SECONDS,
                "estimated_seconds": estimated_seconds,
            }
        )

    return app


def main() -> None:
    logging.getLogger("werkzeug").setLevel(logging.ERROR)
    app = create_app()

    print()
    print(f"{APP_NAME} iniciado")
    print(f"Acesse: http://{DEFAULT_HOST}:{DEFAULT_PORT}")
    print("Mova o mouse para o canto superior esquerdo para interromper a digitacao.")
    print()

    app.run(host=DEFAULT_HOST, port=DEFAULT_PORT, debug=False)
