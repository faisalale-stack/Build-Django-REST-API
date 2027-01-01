import requests


endpoint = "http://localhost:8000/api/" 

get_response = requests.post(endpoint, json={"title": "hereeeeee", "content": "this is data", "price": 11}) # HTTP Request

print(get_response.json())
