from flask import Flask, request
import json, datetime

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    entry = {"received_at": str(datetime.datetime.utcnow()), "payload": data}
    with open("webhook_log.jsonl", "a") as f:
        f.write(json.dumps(entry) + "\n")
    print("Received escalation:", entry)
    return {"status": "logged"}, 200

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
