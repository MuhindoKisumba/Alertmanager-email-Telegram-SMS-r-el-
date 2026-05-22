############################################################
# SMS GATEWAY API
############################################################

from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

############################################################
# CONFIG
############################################################

SMS_API_KEY = "SMS_API_KEY"
SMS_URL = "https://api.smsprovider.com/send"

############################################################
# SEND SMS
############################################################

@app.route("/send", methods=["POST"])
def send_sms():

    data = request.json

    payload = {
        "to": "+243900000000",
        "message": f"""
OMS RDC ALERT

Severity: {data.get('severity')}

Alert:
{data.get('alertname')}
"""
    }

    headers = {
        "Authorization": f"Bearer {SMS_API_KEY}"
    }

    response = requests.post(
        SMS_URL,
        json=payload,
        headers=headers
    )

    return jsonify({
        "status": "sent",
        "provider_status": response.status_code
    })

############################################################
# RUN
############################################################

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )