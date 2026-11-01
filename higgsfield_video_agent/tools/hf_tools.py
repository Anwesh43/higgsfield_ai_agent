from services.hf_service import HFService 
from moviepy import VideoFileClip, concatenate_videoclips
from typing import List 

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

def combineVideoClips(videoFileNames : List[str], combinedVideoFileName : str):
    print(f"Calling combineVideoClips tool for {', '.join(videoFileNames)}")
    videoClips = [VideoFileClip(videoFileName) for videoFileName in videoFileNames]
    movieClip = concatenate_videoclips(videoClips, method = "compose")
    movieClip.write_videofile(combinedVideoFileName, fps=24, audio=True, codec = "libx264", audio_codec = "aac")
    for clip in videoClips:
        clip.close()
    movieClip.close()
    return {
        "status": "success",
        "message": f"created combined video clip at {combinedVideoFileName}"
    }

def getTools():
    return list(set([
        downloadFile, 
        generateImage, 
        generateVideo, 
        getRequestStatusOfGeneration,
        combineVideoClips
    ]))