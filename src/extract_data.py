from pathlib import Path
from dotenv import load_dotenv
import os
import requests
import json

env_file = Path(__file__).resolve().parent.parent / 'config' / '.env'
load_dotenv(env_file)

API_URL = os.getenv('API_URL')
api_endpoints = ['products', 'users', 'carts', 'posts', 'comments']

def extract_sales_data(api_url: str, api_endpoints: list[str]):
    for endpoint in api_endpoints:
        response = requests.get(f'{api_url}/{endpoint}')
        response.raise_for_status()
        data = response.json()

        with open(f'data/{endpoint}.json', 'w') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)


extract_sales_data(API_URL, api_endpoints)