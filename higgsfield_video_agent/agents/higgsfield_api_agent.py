from tools.hf_tools import getTools 
from prompts.higgsfield_api_prompt import HF_SYSTEM_PROMPT
from dotenv import load_dotenv 
from pydantic_ai import Agent 

load_dotenv()

agent = Agent(
    model = 'openai:gpt-5.5',
    tools = getTools()
    system_prompt = HF_SYSTEM_PROMPT
)

async def createVideoWithHFApis(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = '')
            