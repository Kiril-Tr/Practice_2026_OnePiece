import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print(response.status_code)
print(response.headers)
print(response.json())

data = {"title": "Wanted: Monkey D. Luffy", "body": "Bounty: 3,000,000,000", "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=data)
print(response.status_code)
print(response.json())