from flask import Flask, jsonify

app = Flask(__name__)

@app.get('/')
def home():
    return jsonify({
        "status": "online",
        "ship": "Thousand Sunny",
        "captain": "Monkey D. Luffy",
        "database": "PostgreSQL connected"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)