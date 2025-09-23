# Note: assumes use of an async function or the "python -m asyncio" asynchronous REPL
# Requires Python SDK version 1.5.0 or later
import lmstudio as lms
import PySimpleGUI as sg
import asyncio

class chat:
    def __init__(self):
        pass

    LLM_model = "deepseek/deepseek-r1-0528-qwen3-8b"

    async def execute_chat(self):
        async with lms.AsyncClient() as client:
            model = await client.llm.model(self.LLM_model)
            result = await model.respond("What is the meaning of life?")

        print(result)
        
        return result

