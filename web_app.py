
import os
from flask import Flask, request, jsonify, render_template_string
from hybrid_brain import HybridBrain

app = Flask(__name__)
brain = HybridBrain()

@app.before_request
def protect_app():

    if request.path == "/health":
        return None

    username = os.environ.get("APP_USERNAME")
    password = os.environ.get("APP_PASSWORD")

    if not username or not password:
        return jsonify({
            "error": "Application security is not configured."
        }), 503

    auth = request.authorization

    if (
        not auth
        or not hmac.compare_digest(auth.username, username)
        or not hmac.compare_digest(auth.password, password)
    ):
        return (
            "Login required",
            401,
            {"WWW-Authenticate": 'Basic realm="JARVIS AI"'}
        )

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>JARVIS-ULTRON HYBRID AI</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #080d18;
            color: white;
        }
        header {
            text-align: center;
            padding: 22px;
            background: #101b30;
            color: #48d9ff;
        }
        #chat {
            max-width: 750px;
            margin: 20px auto;
            padding: 15px;
            min-height: 55vh;
        }
        .message {
            padding: 13px;
            margin: 12px 0;
            border-radius: 12px;
            line-height: 1.5;
            overflow-wrap: anywhere;
        }
        .user { background: #18365b; }
        .jarvis { background: #17283a; }
        form {
            display: flex;
            gap: 8px;
            max-width: 750px;
            margin: 15px auto;
            padding: 10px;
        }
        input {
            flex: 1;
            min-width: 0;
            padding: 14px;
            border-radius: 10px;
            border: 1px solid #48d9ff;
            background: #101b30;
            color: white;
        }
        button {
            padding: 12px 18px;
            background: #087da5;
            color: white;
            border: 0;
            border-radius: 10px;
        }
    </style>
</head>
<body>
    <header>
        <h2>JARVIS-ULTRON HYBRID AI</h2>
        <p>HYBRID SYSTEM ONLINE</p>
    </header>

    <div id="chat">
        <div class="message jarvis">
            JARVIS: Hello! How can I help you?
        </div>
    </div>

    <form id="chatForm">
        <input id="message" placeholder="Talk to JARVIS..." required>
        <button type="submit">Send</button>
    </form>

    <script>
        const form = document.getElementById("chatForm");
        const input = document.getElementById("message");
        const chat = document.getElementById("chat");

        function addMessage(name, text, type) {
            const div = document.createElement("div");
            div.className = "message " + type;
            div.textContent = name + ": " + text;
            chat.appendChild(div);
        }

        form.addEventListener("submit", async function(event) {
            event.preventDefault();

            const message = input.value.trim();
            if (!message) return;

            addMessage("YOU", message, "user");
            input.value = "";

            try {
                const response = await fetch("/chat", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({message: message})
                });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.error || "Request failed");
                }

                addMessage("JARVIS", data.response, "jarvis");

            } catch (error) {
                addMessage("SYSTEM", error.message, "jarvis");
            }
        });
    </script>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Please enter a message."}), 400

    if len(message) > 4000:
        return jsonify({"error": "Message is too long."}), 400

    try:
        result = brain.process(message.strip())
        return jsonify({
            "response": result["response"],
            "ultron_analysis": result["ultron_analysis"],
            "system": result["system"]
        })
    except Exception:
        app.logger.exception("Chat processing failed")
        return jsonify({"error": "The AI system encountered an error."}), 500


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "online"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
