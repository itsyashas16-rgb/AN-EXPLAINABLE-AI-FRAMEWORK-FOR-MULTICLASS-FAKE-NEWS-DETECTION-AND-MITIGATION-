import os
import requests
BASE_URL=os.getenv('NEWS_API_URL','http://127.0.0.1:8000')
def get(path,timeout=10):
    response=requests.get(f'{BASE_URL}{path}',timeout=timeout); response.raise_for_status(); return response.json()
def post(path,payload,timeout=30):
    response=requests.post(f'{BASE_URL}{path}',json=payload,timeout=timeout); response.raise_for_status(); return response.json()
