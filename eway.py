import json
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def eway_encrypt():
    # Get query parameters
    card = request.args.get('card')
    eway_key = request.args.get('ewayKey')

    if not card or not eway_key:
        return jsonify({"error": "Missing required parameters: card, ewayKey"}), 400

    # Remote API request
    url = "https://asianprozyy.us/encrypt/eway"
    headers = {
        'User-Agent': 'PostmanRuntime/7.31.1',
        'Content-Type': 'application/json'
    }
    payload = {"card": card, "ewayKey": eway_key}

    try:
        response = requests.post(url, headers=headers, json=payload, verify=False)
    except requests.RequestException as e:
        return jsonify({"error": "Failed to connect to remote server", "details": str(e)}), 500

    # Parse JSON response
    try:
        data = response.json()
    except ValueError:
        return jsonify({"error": "Invalid response from remote server", "raw": response.text}), 502

    return jsonify(data)

# Entry point for Render
if __name__ == '__main__':
    # Use port from environment variable if provided by Render
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
