from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"message": "Hello from the Python Flask Backend!", "status": "Running"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)