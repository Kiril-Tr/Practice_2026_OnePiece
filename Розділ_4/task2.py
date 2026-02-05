from flask import Flask, jsonify, request

app = Flask(__name__)
users = [
    {"id": 1, "name": "Monkey D. Luffy", "role": "Captain", "bounty": 3000000000},
    {"id": 2, "name": "Roronoa Zoro", "role": "Swordsman", "bounty": 1111000000}
]

def response(status, data=None, message=""):
    return jsonify({"status": status, "data": data, "message": message})

@app.route('/')
def home():
    return "Welcome to the Thousand Sunny! Go to <a href='/users'>/users</a> to see the crew."

@app.route('/users', methods=['GET'])
def get_users():
    return response("success", users)

@app.route('/users', methods=['POST'])
def create_user():
    user = {"id": users[-1]["id"] + 1, **request.json}
    users.append(user)
    return response("success", user, "Nakama added"), 201

@app.route('/users/<int:uid>', methods=['GET'])
def get_user(uid):
    user = next((u for u in users if u["id"] == uid), None)
    return response("success", user) if user else (response("error", message="Pirate not found"), 404)

@app.route('/users/<int:uid>', methods=['PUT'])
def update_user(uid):
    user = next((u for u in users if u["id"] == uid), None)
    if user:
        user.update(request.json)
        return response("success", user, "Bounty updated")
    return response("error", message="Pirate not found"), 404

@app.route('/users/<int:uid>', methods=['DELETE'])
def delete_user(uid):
    user = next((u for u in users if u["id"] == uid), None)
    if user:
        users.remove(user)
        return response("success", message="Left the crew")
    return response("error", message="Pirate not found"), 404

if __name__ == '__main__':
    app.run(port=5000)