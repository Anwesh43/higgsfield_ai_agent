from agents.higgsfield_agent import generateImagesAndAudios
import asyncio 
import sys 

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = " ".join(sys.argv)
    asyncio.run(generateImagesAndAudios(prompt))
