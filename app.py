from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>MAVOLA WEBSITE WORKING ✅</h1>
    <p>Your Flask app is running correctly.</p>
    """

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=10000)