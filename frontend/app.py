from flask import Flask
import requests

app = Flask(__name__)

@app.route('/')
def home():
    res = requests.get("http://backendapp:5000/joke").json()
    return f"<h1>{res['joke']}</h1>"

app.run(host="0.0.0.0", port=5001)
