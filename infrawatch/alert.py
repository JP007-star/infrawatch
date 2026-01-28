import requests

def send_alert(webhook_url, message):
    payload = {
        "text": message
    }

    requests.post(webhook_url, json=payload)
