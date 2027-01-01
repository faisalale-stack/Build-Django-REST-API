import requests

#headers = {'Authorization': 'Bearer d651812f78ef639fc3d1b97b5637c4e55b785027'}
endpoint = "http://localhost:8000/api/products/" 

data = {
    "title": "very good.",
    "price": 23
}
#get_response = requests.post(endpoint, json=data,headers = headers) 
get_response = requests.post(endpoint, json=data,headers = headers) 
print(get_response.json())