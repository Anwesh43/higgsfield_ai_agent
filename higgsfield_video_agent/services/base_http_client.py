import requests 
from urllib.parse import urlencode 
from typing import Dict 

class BaseHTTPClient:
    def __init__(self, baseURL : str):
        self.baseURL = baseURL 

    def getCall(self, endpoint : str, qpParams : Dict = {}, headers : Dict = {}):
        response = requests.get(f"{self.baseURL}/{endpoint}?{urlencode(qpParams)}", headers=headers)
        response.raise_for_status()
        return response.json()

    def postCall(self, endpoint : str, body : Dict, headers : Dict = {}):
        response = requests.post(f"{self.baseURL}/{endpoint}", json = body, headers = headers)
        response.raise_for_status()
        return response.json()


    @staticmethod 
    def downloadFile(url : str, fileName : str):
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(fileName, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
        return {
            "status": "success",
            "message": f"File created from url {fileName}"
        }

