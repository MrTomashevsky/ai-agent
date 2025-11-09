from flask import Flask, render_template, request, jsonify, session
from datetime import datetime
import uuid
import os
from DesigionMaking import execution, choiseCorrectFunction
from ErrorOutput import printStdout

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "fallback-secret-key")

# Хранилище для истории диалогов
conversation_history = {}


@app.route("/")
def index():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
        conversation_history[session["session_id"]] = []

    return render_template("index.html")


@app.route("/send_message", methods=["POST"])
def send_message():
    try:
        user_message = request.form.get("text", "").strip()
        session_id = session.get("session_id", str(uuid.uuid4()))

        if not user_message:
            return jsonify({"error": "Сообщение не может быть пустым"}), 400

        # Инициализируем историю для сессии, если нужно
        if session_id not in conversation_history:
            conversation_history[session_id] = []

        # Сохраняем сообщение пользователя
        conversation_history[session_id].append(
            {
                "role": "user",
                "text": user_message,
                "timestamp": datetime.now().isoformat(),
            }
        )

        printStdout(f"- Обрабатываем запрос: '{user_message}'")

        # Используем существующую логику обработки
        category = choiseCorrectFunction(user_message)
        printStdout(f"- Определена категория: '{category}'")

        answer = execution(category, user_message)
        printStdout(f"- Получен ответ: '{answer}'")

        # Сохраняем ответ ассистента
        conversation_history[session_id].append(
            {
                "role": "assistant",
                "text": answer,
                "category": category,
                "timestamp": datetime.now().isoformat(),
            }
        )

        return jsonify(
            {
                "success": True,
                "answer": answer,
                "category": category,
                "session_id": session_id,
            }
        )

    except Exception as e:
        printStdout(f"Ошибка при обработке сообщения: {str(e)}")
        return jsonify({"error": f"Ошибка обработки: {str(e)}"}), 500


@app.route("/get_history")
def get_history():
    session_id = session.get("session_id")
    if session_id and session_id in conversation_history:
        return jsonify(
            {"history": conversation_history[session_id], "session_id": session_id}
        )
    return jsonify({"history": [], "session_id": session_id})


@app.route("/clear_history", methods=["POST"])
def clear_history():
    session_id = session.get("session_id")
    if session_id and session_id in conversation_history:
        conversation_history[session_id] = []
    return jsonify({"success": True})


@app.route("/health")
def health_check():
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
