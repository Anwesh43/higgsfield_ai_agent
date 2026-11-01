from agents.higgsfield_api_agent import createVideoWithHFApis
import sys 
import asyncio 

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = " ".join(sys.argv[1:])
    asyncio.run(createVideoWithHFApis(prompt=prompt)) 
    