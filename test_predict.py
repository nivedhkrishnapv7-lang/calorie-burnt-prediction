import urllib.request
import json

url = 'http://127.0.0.1:5000/predict'
data = json.dumps({
    'gender': 1,
    'age': 30,
    'height': 175.0,
    'weight': 70.0,
    'duration': 30.0,
    'heart_rate': 120,
    'body_temp': 38.5
}).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req, timeout=10) as resp:
    print(resp.read().decode())
