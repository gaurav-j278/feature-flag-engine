from flask import Flask, request
import json

app = Flask(__name__)

@app.route("/config")
def config():
    with open("config.json", "r") as file:
        data = json.load(file)

    return data

@app.route("/update", methods=["POST"])
def update():
    new_data = request.json

    with open("config.json", "w") as file:
        json.dump(new_data, file, indent=4)

    return {"message": "Config updated successfully"}

if __name__ == "__main__":
    app.run(debug=True)