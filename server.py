from flask import Flask

app = Flask(__name__)

@app.route("/config")
def config():
    return {
        "dark_mode": True,
        "welcome_message": "Hello World"
    }

if __name__ == "__main__":
    app.run(debug=True)