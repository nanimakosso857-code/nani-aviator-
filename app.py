import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

API_KEY = os.environ.get("GAMEDATA365_API_KEY")
API_URL = "https://api.gamedata365.com/v1/crash/live"

@app.route("/")
def home():
    return "NANI AVIATOR AI fonctionne !"

@app.route("/api/live")
def live():
    if not API_KEY:
        return jsonify({"error": "Clé API non configurée"}), 503

    try:
        response = requests.get(
            API_URL,
            headers={"X-API-Key": API_KEY},
            timeout=15
        )
        response.raise_for_status()
        data = response.json()

        games = [
            game for game in data.get("games", [])
            if game.get("game_id") == "aviator"
        ]

        return jsonify({
            "status": "ok",
            "games": games
        })

    except requests.RequestException:
        return jsonify({"error": "Source de données indisponible"}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
