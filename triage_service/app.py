from flask import Flask, request
import requests

app = Flask(__name__)
WEBHOOK_URL = "http://webhook_receiver:5001/webhook"

@app.route("/triage", methods=["POST"])
def triage():
    ticket = request.get_json()
    priority = "urgent" if "urgent" in ticket.get("text", "").lower() else "normal"

    if priority == "urgent":
        try:
            requests.post(WEBHOOK_URL, json={"ticket": ticket, "priority": priority}, timeout=5)
        except requests.exceptions.RequestException as e:
            return {"error": f"webhook call failed: {e}"}, 502

    return {"priority": priority, "escalated": priority == "urgent"}

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
