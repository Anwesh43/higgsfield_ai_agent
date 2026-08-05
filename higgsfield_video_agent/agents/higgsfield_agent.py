from pydantic_ai import Agent 
from dotenv import load_dotenv
from tools.command_executor_tool import executeCommand, downloadFile, getImages
from prompts.higgsfield_prompt import SYSTEM_PROMPT

load_dotenv()

agent = Agent(
    model = "openai-chat:gpt-5.2",
    system_prompt = SYSTEM_PROMPT,
    tools = [executeCommand, downloadFile, getImages]
)

async def generateImagesAndAudios(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = "")
