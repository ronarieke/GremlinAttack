from flask import Flask, jsonify
import socket

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify({
        "message": "Hello from GremlinAttack!",
        "hostname": socket.gethostname(),
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200
