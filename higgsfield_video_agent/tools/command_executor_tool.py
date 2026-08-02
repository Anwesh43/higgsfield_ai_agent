import subprocess 
import requests 

def executeCommand(commandStr : str):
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
    try:
        print(f"Calling downloadImage tool for {fileUrl}")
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