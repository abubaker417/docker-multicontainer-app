from flask import Flask, jsonify
import random

app = Flask(__name__)

jokes = [
    "Why did the programmer quit his job? Because he didn’t get arrays!",
    "Debugging: Removing the needles from the haystack.",
    "I would tell you a UDP joke, but you might not get it."
]

@app.route('/joke')
def get_joke():
    return jsonify({"joke": random.choice(jokes)})

app.run(host="0.0.0.0", port=5000)
