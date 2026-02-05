from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import bcrypt

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "gomu-gomu-no-secret"
jwt = JWTManager(app)
users = {}

@app.route('/register', methods=['POST'])
def register():
    pw = bcrypt.hashpw(request.json['password'].encode('utf-8'), bcrypt.gensalt())
    users[request.json['username']] = pw
    return jsonify({"msg": "Nakama registered"})

@app.route('/login', methods=['POST'])
def login():
    u = request.json.get('username')
    p = request.json.get('password').encode('utf-8')
    if u in users and bcrypt.checkpw(p, users[u]):
        return jsonify({"token": create_access_token(identity=u)})
    return jsonify({"msg": "Bad credentials"}), 401

@app.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    return jsonify({"user": get_jwt_identity(), "role": "Captain", "bounty": "3,000,000,000"})

if __name__ == '__main__':
    app.run(port=5000)