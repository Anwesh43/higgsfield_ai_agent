import subprocess 
import requests 
from services.image_service import ImageService

imageService = ImageService()

class ExecuteToolCallLimiter:
    def __init__(self, limit : int):
        self.count = 0 
        self.limit = limit 

    def increment(self):
        if self.count < self.limit:
            self.count = self.count + 1

    def isToolCallLimited(self):
        return self.count == self.limit 

toolCallLimiter = ExecuteToolCallLimiter(4)

def executeCommand(commandStr : str):
    if toolCallLimiter.isToolCallLimited():
        return {
            "status": "error",
            "message": "tool call limit has reached"
        }
    print("Calling executeCommand tool")
    commandStr = commandStr.replace("bash", "").replace("````", "").strip()
    if not(commandStr.startswith("higgsfield")):
        print("Command is not starting with higgsfield", commandStr)
        return {
            "status": "error", 
            "message": "command is not a higgsfield command"
        }
    try:
        print("command string", commandStr)
        command = subprocess.run(commandStr, capture_output=True, text=True, shell=True)
        print("Command output", command.stdout, command.stderr)
        return command.stdout
    except Exception as e:
        print("Error", e)
        return {
            "status": "error"
        }

def downloadFile(fileUrl : str, fileName : str):
    print(f"Calling downloadImage tool for {fileUrl}")
    try:
        with requests.get(fileUrl, stream=True) as response:
            with open(fileName, "wb") as f:
                for token in response.iter_content(chunk_size = 1024 * 1024):
                    if token:
                        f.write(token)
            return {
                "status": "success",
                "message": f"saved {fileUrl} to {fileName}"
            }
    except Exception as e:
        print("Error", e)
        return {
            "status": "error"
        }

def getImages(query : str):
    print(f"Calling getImages tool {query}")
    return imageService.getImages(query=query)
