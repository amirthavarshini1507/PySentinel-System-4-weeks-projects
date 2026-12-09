
from flask import Flask, send_file
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
STATUS_FILE = BASE_DIR / "status.html"


@app.route("/")
def dashboard():

    if not STATUS_FILE.exists():
        return """
        <h2>PySentinel Dashboard</h2>
        <p>No monitoring results yet.</p>
        <p>Start monitoring using main.py first.</p>
        """, 404

    return send_file(STATUS_FILE)


@app.route("/health")
def health():

    return {
        "application": "PySentinel",
        "status": "running"
    }


if __name__ == "__main__":

    print("PySentinel Flask Dashboard Started!")
    print("Open http://127.0.0.1:5000 in your browser.")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
