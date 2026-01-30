from flask import Flask, request
import requests
import os

app = Flask(__name__)

ACCESS_TOKEN = os.getenv("MP_TOKEN")

@app.route("/", methods=["GET"])
def home():
    return "Webhook Mercado Pago online"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    payment_id = None
    if data and "data" in data:
        payment_id = data["data"].get("id")

    if payment_id:
        headers = {
            "Authorization": f"Bearer {ACCESS_TOKEN}"
        }

        r = requests.get(
            f"https://api.mercadopago.com/v1/payments/{payment_id}",
            headers=headers
        )

        payment = r.json()

        if payment.get("status") == "approved":
            print("Pagamento aprovado!")

    return "OK", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=port)
