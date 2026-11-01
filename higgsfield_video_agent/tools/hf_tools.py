from services.hf_service import HFService 

hfService = HFService()

def generateImage(prompt : str, resolution: str = '1k', aspectRatio: str = '1:1'):
    print(f"Calling generateImage for ```{prompt}```")
    return hfService.generateImage(prompt=prompt, resolution=resolution, aspectRatio=aspectRatio)

def generateVideo(prompt : str, startImageUrl: str, endImageUrl: str, duration: int = 5):
    print(f"Calling generateVideo for ```{prompt}``` with {startImageUrl} and {endImageUrl}")
    return hfService.generateVideo(prompt=prompt, startImage=startImageUrl, endImage=endImageUrl, duration=duration)

def getRequestStatusOfGeneration(requestId : str):
    print(f"Calling getRequestStatusOfGeneration for {requestId}")
    return hfService.getRequest(requestId=requestId)

def downloadFile(url : str, fileName : str):
    print(f"Calling downloadFile tool for {url} and {fileName}")
    return hfService.downloadImage(url=url, fileName=fileName)

def getTools():
    return list(set([
        downloadFile, 
        generateImage, 
        generateVideo, 
        getRequestStatusOfGeneration
    ]))