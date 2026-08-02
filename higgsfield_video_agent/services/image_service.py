from services.base_http_client import BaseHTTPClient 
import os 
from dotenv import load_dotenv

load_dotenv()

class ImageService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])

    def getImages(self, query : str):
        try:
            qpParams = {
                "engine": "google_images",
                "q": query,
                "api_key": os.environ["SERP_API_KEY"]
            }
            response = self.client.getCall("search", qpParams=qpParams)
            return response["images_results"]
        except Exception as e:
            print("Error", e)
            return {
                "status": "error",
                "message": "Error getting messages"
            }