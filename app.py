from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

tasks = []

@app.route("/add-task", methods=["POST"])
def add_task():
    data = request.get_json()
    task = data.get("task")
    tasks.append(task)
    return jsonify({"task": task})

if __name__ == "__main__":
    app.run(debug=True)