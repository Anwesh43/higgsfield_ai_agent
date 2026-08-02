import subprocess 
import requests 

class ExecuteToolCallLimiter:
    def __init__(self, limit : int):
        self.count = 0 
        self.limit = 0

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
    if not(commandStr.startswith("higgsfield")):
        return 
    try:
        command = subprocess.run(commandStr.split(" "), capture_output=True, text=True)
        return command.stdout
    except Exception as e:
        print("Error", e)
        return {
            "status": "error"
        }

def downloadImage(fileUrl : str, fileName : str):
    print(f"Calling downloadImage tool for {fileUrl}")
    try:
        response = requests.get(fileUrl)
        data = response.content 
        with open(fileName, "wb") as f:
            f.write(data)
        return {
            "status": "success",
            "message": f"saved {fileUrl} to {fileName}"
        }
    except Exception as e:
        print("Error", e)
        return {
            "status": "error"
        }