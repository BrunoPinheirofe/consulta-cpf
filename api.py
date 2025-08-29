import requests
import os
from dotenv import load_dotenv
from datetime import datetime



def get_cpf_situation(cpf, data_nascimento):

    load_dotenv()
    token = os.getenv("API_TOKEN")
    print(token)
    
    url = "https://api.cpfhub.io/api/cpf"
    headers = {"x-api-key": token,
               "Content-Type": "application/json"
               }
    body = {
        "cpf": cpf,
        "birthDate": data_nascimento
    }
    response = requests.post(url, headers=headers,json=body)
    print(response.json())
    return response.json(), response.status_code

