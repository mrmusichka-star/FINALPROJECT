import os
import threading
import tkinter as tk
from dotenv import load_dotenv
from google import genai


MODEL_NAME = "gemini-3.5-flash"


def get_api_key():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return ""
    return api_key.strip()


def ask_gemini(prompt):
    api_key = get_api_key()
    if not api_key:
        return "Не найден GEMINI_API_KEY в .env"

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    if response.text:
        return response.text.strip()
    return "Пустой ответ от модели"


def set_text_widget(text_widget, message):
    text_widget.config(state="normal")
    text_widget.delete("1.0", tk.END)
    text_widget.insert("1.0", message)
    text_widget.config(state="disabled")


def worker(prompt, answer_text, root):
    try:
        answer = ask_gemini(prompt)
    except Exception as exc:
        answer = f"Ошибка: {exc}"

    def update_ui():
        set_text_widget(answer_text, answer)

    root.after(0, update_ui)


def send_from_entry(entry, answer_text, root):
    prompt = entry.get().strip()
    if not prompt:
        set_text_widget(answer_text, "Введите запрос")
        return

    set_text_widget(answer_text, "Думаю...")
    thread = threading.Thread(
        target=worker,
        args=(prompt, answer_text, root),
        daemon=True
    )
    thread.start()