from flask import Flask
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
Version: 3
Host: {socket.gethostname()}
Build: {os.getenv('BUILD_NUMBER', 'Unknown')}
"""
