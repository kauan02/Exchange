import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_exchange_rate(from_currency, to_currency):
    api_key = os.getenv("EXCHANGE_API_KEY")
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_currency}/{to_currency}"
    
    response = requests.get(url)
    data = response.json()
    return data