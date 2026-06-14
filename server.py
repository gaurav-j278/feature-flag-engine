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


@app.route("/toggle", methods=["POST"])
def toggle():
    flag = request.json["flag"]

    with open("config.json", "r") as file:
        data = json.load(file)

    if flag not in data:
        return {"error": "Flag not found"}, 404

    if not isinstance(data[flag], bool):
        return {"error": "Not a boolean feature flag"}, 400

    data[flag] = not data[flag]

    with open("config.json", "w") as file:
        json.dump(data, file, indent=4)

    return {
        "flag": flag,
        "new_value": data[flag]
    }
@app.route("/add_flag", methods=["POST"])
def add_flag():
    flag_name = request.json["flag"]

    with open("config.json", "r") as file:
        data = json.load(file)

    if flag_name in data:
        return {"error": "Flag already exists"}, 400

    data[flag_name] = False

    with open("config.json", "w") as file:
        json.dump(data, file, indent=4)

    return {
        "message": "Flag created",
        "flag": flag_name
    }
@app.route("/delete_flag", methods=["POST"])
def delete_flag():
    flag_name = request.json["flag"]
    with open("config.json", "r") as file:
        data = json.load(file)
    if flag_name not in data:
        return {"error": "flag not found"}, 404

    if not isinstance(data[flag_name], bool):
        return {"error": "Not a feature flag"}, 400
    if flag_name in data :
        del data[flag_name]
        with open("config.json", "w") as file:
            json.dump(data, file, indent=4)
        return {
            "message": "flag deleted",
            "flag": flag_name
        }
    
    
if __name__ == "__main__":
    app.run(debug=True)