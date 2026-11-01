from services.base_http_client import BaseHTTPClient 
from dotenv import load_dotenv 
import os 
from typing import Dict 
import json 
import datetime 
import time 
load_dotenv()

class HFService:

    def __init__(self):
        self.client = BaseHTTPClient(os.environ["HF_BASE_URL"])
        self.headers = {
            "Authorization": f"Key {os.environ["HF_API_KEY"]}"
        }

    def _handleError(self, e):
        print("Error", str(e))
        return {
            "status": "Error",
            "message": str(e)
        }

    def _logFile(self, response : Dict):
        fileName = f"response_{datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}.log.txt"
        with open(fileName, "w") as f:
            f.write(json.dumps(response))
        print(f"logged response to {fileName}")

    def generateImage(self, prompt : str, resolution : str, aspectRatio : str):
        try:
            body = {
                "prompt": prompt,
                "resolution": resolution,
                "aspect_ratio": aspectRatio
            }
            response = self.client.postCall("alibaba/qwen-image-3/text-to-image", body=body, headers=self.headers)
            self._logFile(response=response)
            return response 
        except Exception as e:
            return self._handleError(e)


    def generateVideo(self, prompt : str, startImage : str, endImage : str, duration : int, ):
        try:
            body = {
                "prompt": prompt, 
                "image_url": startImage, 
                "end_image_url": endImage,
                "duration": duration
            }
            response = self.client.postCall("wan/v2.7/image-to-video", body = body, headers = self.headers)
            self._logFile(response=response)
            return response
        except Exception as e:
            return self._handleError(e)

    def getRequest(self, requestId : str):
        time.sleep(18)
        try:
            response = self.client.getCall(f"requests/{requestId}/status", headers = self.headers)
            self._logFile(response=response)
            return response
        except Exception as e:
            return self._handleError(e)

    def downloadImage(self, url : str, fileName : str):
        try:
            response =  BaseHTTPClient.downloadFile(url, fileName=fileName)
            self._logFile(response=response)
            return response
        except Exception as e:
            return self._handleError(e)

