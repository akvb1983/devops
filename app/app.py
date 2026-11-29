from flask import Flask
import socket

app = Flask(__name__)
iiiiii
VERSION = "5"

@app.route("/")
def home():
    return f"Employee Portal Version {VERSION} - {socket.gethostname()}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
