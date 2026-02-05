import requests

BASE_URL = "http://127.0.0.1:5000"

print("--- 1. TRYING TO ENTER WITHOUT TICKET (TOKEN) ---")
response = requests.get(f"{BASE_URL}/profile")
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}\n")

print("--- 2. REGISTERING NEW PIRATE ---")
user_data = {"username": "Sanji", "password": "AllBlueIsReal"}
requests.post(f"{BASE_URL}/register", json=user_data)
print("Registered: Sanji\n")

print("--- 3. LOGGING IN (GETTING TOKEN) ---")
login_resp = requests.post(f"{BASE_URL}/login", json=user_data)
token = login_resp.json()["token"]
print(f"Token received: {token[:20]}...\n")

print("--- 4. ACCESSING PROFILE WITH TOKEN ---")
headers = {"Authorization": f"Bearer {token}"}
profile_resp = requests.get(f"{BASE_URL}/profile", headers=headers)
print(f"Status: {profile_resp.status_code}")
print(f"Secret Data: {profile_resp.json()}")